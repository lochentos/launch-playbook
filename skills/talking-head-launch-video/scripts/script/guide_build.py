"""Timing guide for the recording session: the source demo cut to the script's timing, one row per line, with a caption bar
(row, kind, seconds, source range, the line), a progress bar per row, the planned music (full / duck / bed / none) and a
running timecode. The presenter records against it; it's also the first rough cut. Dark "vintage" look, kept for the final edit of the reference video.
usage: python3 guide_build.py SPEC.py SRC.mp4 OUT.mp4 [row numbers to rebuild only those]
SPEC.py defines WPS (words per second for rows without a fixed length), ROWS and CARDS (see guide_spec_example.py)."""
import subprocess, os, textwrap, sys
SPEC, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
exec(open(SPEC).read())
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H, BAR = 1042, 720, 190
COL = {"VO": "white", "REACT": "0xFFB347", "MUSIC": "0x8DE36B", "TITLE": "0xBBBBBB", "CAM": "0xBBBBBB", "END": "0xBBBBBB"}
NAME = {"VO": "VO", "REACT": "REACTION (on camera)", "MUSIC": "MUSIC - no VO", "TITLE": "VO over TITLE CARD", "CAM": "YOU ON CAMERA", "END": "END CARD"}
def ts(x): return f"{int(x//60)}:{x%60:04.1f}"
def slot(r):
    k, line, s = r[:3]
    return s if s is not None else max(1.0, round(len(line.split()) / WPS, 1))
WD = os.path.dirname(os.path.abspath(OUT)) + '/guide_seg'; os.makedirs(WD, exist_ok=True)
only = set(int(a) for a in sys.argv[4:]) or None
for i, r in enumerate(ROWS, 1):
    if only and i not in only: continue
    kind, line, _, rg, amode, gain = r[:6]; bed = r[6] if len(r) > 6 else None; D = slot(r)
    src = ' + '.join(f"{ts(p[0])}-{ts(p[1])}" for p in rg) if rg else "new footage" if kind == "CAM" else "graphic"
    open(f'{WD}/h{i}.txt', 'w').write(f"#{i}   {NAME[kind]}   {D:.1f} s      src {src}")
    open(f'{WD}/b{i}.txt', 'w').write("\n".join(textwrap.wrap(line, 58)))
    inputs = []; fc = []
    if rg:      # source pieces squeezed into the slot by weight (third value), else each piece fills the slot
        pieces = []; tot = sum((p[2] if len(p) > 2 else 0) for p in rg)
        for j, p in enumerate(rg):
            a, b = p[0], p[1]; d = (p[2] * D / tot) if len(p) > 2 else D
            inputs += ["-ss", f"{a:.3f}", "-t", f"{b-a:.3f}", "-i", SRC]
            fc.append(f"[{j}:v]setpts=PTS-STARTPTS,setpts={d/(b-a):.5f}*PTS,fps=30,scale={W}:{H},trim=duration={d:.3f},setpts=PTS-STARTPTS[v{j}]"); pieces.append(f"[v{j}]")
        fc.append("".join(pieces) + f"concat=n={len(pieces)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=1,trim=duration={D:.3f}[vid]")
    else:       # graphic / on-camera placeholder card
        open(f'{WD}/c{i}.txt', 'w').write(r[7] if len(r) > 7 else CARDS[kind])
        inputs += ["-f", "lavfi", "-t", f"{D:.3f}", "-i", f"color=c=0x15171c:s={W}x{H}:r=30"]
        fc.append(f"[0:v]drawtext=fontfile={FB}:textfile={WD}/c{i}.txt:fontsize=44:fontcolor=white:x=(w-tw)/2:y=(h-th)/2:line_spacing=14[vid]")
    k = sum(1 for x in inputs if x == "-i")
    inputs += ["-f", "lavfi", "-t", f"{D:.3f}", "-i", f"color=c=0x8DE36B:s={W}x8:r=30"]; pb = k; k += 1
    fc.append(f"[vid]pad={W}:{H+BAR}:0:0:color=0x0b0c0f,drawtext=fontfile={FB}:textfile={WD}/h{i}.txt:fontsize=24:fontcolor={COL[kind]}:x=24:y={H+24},drawtext=fontfile={F}:textfile={WD}/b{i}.txt:fontsize=31:fontcolor=white:x=24:y={H+66}:line_spacing=10[vb]")
    fc.append(f"[vb][{pb}:v]overlay=x='-w+w*t/{D:.3f}':y={H}:shortest=1,format=yuv420p[vout]")
    if amode in ("full", "duck") and rg:
        a = rg[0][0]; g = gain if amode == "full" else -12
        inputs += ["-ss", f"{a:.3f}", "-t", f"{D:.3f}", "-i", SRC]; ai = k; k += 1
        fc.append(f"[{ai}:a]asetpts=PTS-STARTPTS,volume={g}dB,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration={D:.3f}[aout]")
    elif bed:   # music bed from explicit source ranges, -12 dB, fades out
        labs = []
        for j, (a, b) in enumerate(bed):
            inputs += ["-ss", f"{a:.3f}", "-t", f"{b-a:.3f}", "-i", SRC]
            fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[ba{j}]"); labs.append(f"[ba{j}]"); k += 1
        fc.append("".join(labs) + f"concat=n={len(labs)}:v=0:a=1,volume=-12dB,apad,atrim=duration={D:.3f},afade=t=out:st={max(0,D-0.3):.3f}:d=0.3[aout]")
    else:
        inputs += ["-f", "lavfi", "-t", f"{D:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]; ai = k; k += 1
        fc.append(f"[{ai}:a]atrim=duration={D:.3f}[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{D:.3f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", f"{WD}/{i:02d}.mp4"]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode: print(i, "ERR", res.stderr[-600:]); sys.exit(1)
    print(i, end=' ', flush=True)
open(f'{WD}/list.txt', 'w').write(''.join(f"file '{i:02d}.mp4'\n" for i in range(1, len(ROWS) + 1)))
res = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WD}/list.txt",
                      "-vf", f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf:text='%{{pts\\:hms}}':x=w-tw-24:y=h-th-26:fontsize=22:fontcolor=0x8DE36B",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], capture_output=True, text=True)
assert res.returncode == 0, res.stderr[-600:]
tot = sum(slot(r) for r in ROWS); print(f"\n{OUT}  {len(ROWS)} rows  {tot:.1f} s")
