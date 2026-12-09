"""Time remap + virtual camera for one segment of a screen recording.

usage: python3 remap.py SRC OUT.mp4 NFRAMES KNOTS.json CAM.json [--size 1920x1080]

KNOTS.json  [[out_s, src_s], ...]   piecewise-linear map from output time to source time (holds = equal src_s,
                                    ramps = a short out span over a long src span). Source time must not go backwards.
CAM.json    [[t, x, y, w], ...]     camera box in native source px (top-left x, y and width w; height follows the output
                                    aspect). Moves between keys ease in and out; equal keys hold.
Writes OUT.mp4 (30 fps, no audio) and OUT.mp4.map.json = [[out_t, src_t], ...] per frame, which build.py uses to
place audio on the remapped picture.

Frames are decoded once, in order, at native resolution, and each output frame is cropped from the nearest source
frame. Very fast ramps over long 4K spans read a lot of frames: cut instead of ramping more than about 20x."""
import json, subprocess, sys
import numpy as np
from PIL import Image

src, out, N, kf, cf = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
OW, OH = 1920, 1080
if '--size' in sys.argv: OW, OH = map(int, sys.argv[sys.argv.index('--size') + 1].split('x'))
FPS = 30
knots = np.array(json.load(open(kf)), float)
cams = json.load(open(cf))

info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate',
                       '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')
SW, SH = int(info[0]), int(info[1]); num, den = map(float, info[2].split('/')); SFPS = num / den

def src_t(t): return float(np.interp(t, knots[:, 0], knots[:, 1]))
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def cam_at(t):
    if t <= cams[0][0]: return cams[0][1:]
    for a, b in zip(cams, cams[1:]):
        if a[0] <= t <= b[0]:
            u = ease((t - a[0]) / max(1e-6, b[0] - a[0]))
            return [a[i] + (b[i] - a[i]) * u for i in (1, 2, 3)]
    return cams[-1][1:]

ts = [i / FPS for i in range(N)]
st = [src_t(t) for t in ts]
assert all(b >= a - 1e-6 for a, b in zip(st, st[1:])), 'source time goes backwards: split the segment'
s0 = max(0.0, st[0] - 0.05); s1 = st[-1] + 2.0 / SFPS
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{s0:.3f}', '-t', f'{s1 - s0:.3f}', '-i', src, '-map', '0:v:0',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS),
                        '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
fsize = SW * SH * 3
cur, cur_t, idx = None, -1.0, -1
log = []
for i, t in enumerate(ts):
    want = st[i]
    while cur_t + 0.5 / SFPS < want or cur is None:      # advance to the source frame nearest to want
        buf = dec.stdout.read(fsize)
        if len(buf) < fsize: break
        cur = np.frombuffer(buf, np.uint8).reshape(SH, SW, 3); idx += 1; cur_t = s0 + idx / SFPS
    x, y, w = cam_at(t); h = w * OH / OW
    x = min(max(0, x), SW - w); y = min(max(0, y), SH - h)          # keep the box inside the frame
    box = (int(round(x)), int(round(y)), int(round(x + w)), int(round(y + h)))
    frame = Image.fromarray(cur).crop(box).resize((OW, OH), Image.LANCZOS)
    enc.stdin.write(frame.tobytes())
    log.append([round(t, 4), round(cur_t, 4)])
enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.wait()
json.dump(log, open(out + '.map.json', 'w'))
print(f'remap {out} {N} frames, src {st[0]:.2f}-{st[-1]:.2f}s')
