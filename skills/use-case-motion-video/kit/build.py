"""Use-case motion videos: shared build.
usage: python3 build.py <config module, e.g. example_config> [stage ...]
stages: brand base audio ov render comp  (default: all)

Run it from the work folder that holds the config, or set KIT_ROOT to that folder. The kit files are read from this
script's own folder. The brand kit comes from BRAND_KIT (env) or the config's BRAND_KIT, else <work>/brand-kit.
The MP4 lands in OUT_DIR (env, default <work>/out)."""
import sys, os, json, subprocess, shutil, importlib, re
import numpy as np, soundfile as sf, pyloudnorm as pyln
from PIL import Image, ImageDraw

FPS = 30
ROOT = os.path.abspath(os.environ.get('KIT_ROOT', os.getcwd()))     # work folder: configs, rec/, music
KIT = os.path.dirname(os.path.abspath(__file__))                      # this kit: overlay.html, remap.py, levels.py ...
REPO = os.path.abspath(os.path.join(KIT, '..', '..', '..'))          # repo root (tools/brand_build.py)
sys.path.insert(0, ROOT)
name = sys.argv[1].removesuffix('.py')
stages = sys.argv[2:] or ['brand', 'base', 'audio', 'ov', 'render', 'comp']
C = importlib.import_module(name)
BRAND_KIT = os.environ.get('BRAND_KIT') or getattr(C, 'BRAND_KIT', None) or os.path.join(ROOT, 'brand-kit')
W = f'{ROOT}/{name}'
os.makedirs(W + '/segs', exist_ok=True)
ENC = ['-an', '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p']

def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit('cmd failed: ' + ' '.join(map(str, cmd))[:300])
    return r.stdout

def nfr(d): return int(round(d * FPS))

def mask(w, h, path):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=16, fill=255); m.save(path)

# template default palette (the example brand) -> this brand's colours
PALETTE = {'#121212': 'ink', '#FFC94D': 'accent', '#F6F4EF': 'paper', '#BFE3FF': 'accent_2', '#5E5E5A': 'muted', '#DCDCD8': 'line'}

def stage_brand():
    """brand.css, brand.js and fonts/ into the work folder, plus overlay.html and end_card.html in the brand's colours"""
    print(sh(['python3', f'{REPO}/tools/brand_build.py', BRAND_KIT, W]).strip())
    col = json.load(open(os.path.join(BRAND_KIT, 'brand.json')))['colors']
    for f in ('overlay.html', 'end_card.html'):
        s = open(f'{KIT}/{f}').read()
        for hexv, role in PALETTE.items():
            if role in col: s = re.sub(re.escape(hexv), col[role], s, flags=re.I)
        open(f'{W}/{f}', 'w').write(s)

def hook_base(out):
    """white ground + rounded viewer window; pieces = [(src_start, nframes)]"""
    x, y, w, h = C.HOOK['win']; cx, cy, cw, ch = C.HOOK['crop']
    parts = []
    for i, (s0, n) in enumerate(C.HOOK['pieces']):
        p = f'{W}/segs/hk{i}.mp4'
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s0:.3f}', '-t', f'{n / FPS + 0.5:.3f}', '-i', C.SRC, '-vf',
            f'crop={cw}:{ch}:{cx}:{cy},scale={w}:{h}:flags=lanczos,' + (C.HOOK.get('vf', {}).get(i, '') + ',' if C.HOOK.get('vf', {}).get(i) else '') + f'fps=30,trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1', *ENC, p])
        parts.append(p)
    lst = f'{W}/segs/hk.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{W}/segs/hkwin.mp4'])
    mask(w, h, f'{W}/segs/mask.png'); N = sum(n for _, n in C.HOOK['pieces'])
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=white:s=1920x1080:r=30:d={N / FPS + 1}', '-i', f'{W}/segs/hkwin.mp4',
        '-loop', '1', '-i', f'{W}/segs/mask.png', '-filter_complex',
        f'[2:v]format=gray[m];[1:v]format=rgba[v];[v][m]alphamerge[va];[0:v][va]overlay={x}:{y}:shortest=1,trim=end_frame={N},setsar=1', *ENC, out])

def hold(img, n, out):
    sh(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', img, '-vf', f'trim=end_frame={n},setsar=1,format=yuv420p', *ENC, out])

def first_frame(mp4, png): sh(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-frames:v', '1', png])

def remap(key, seg):
    kn, cam = seg['knots'], seg['cam']
    json.dump(kn, open(f'{W}/segs/k_{key}.json', 'w')); json.dump([[t, *c] for t, c in cam], open(f'{W}/segs/c_{key}.json', 'w'))
    n = nfr(kn[-1][0])
    out = f'{W}/segs/{key}.mp4'
    tmp = f'{W}/segs/tmp_{key}.mp4'
    print(sh(['python3', f'{KIT}/remap.py', seg.get('src', C.SRC), tmp, str(n), f'{W}/segs/k_{key}.json', f'{W}/segs/c_{key}.json']).strip())
    os.replace(tmp + '.map.json', out + '.map.json'); os.replace(tmp, out); open(f'{W}/segs/{key}.sig', 'w').write(json.dumps(seg, sort_keys=True))
    return out

def stage_base():
    if hasattr(C, 'HOOK'): hook_base(f'{W}/segs/00_hook.mp4')
    for key, seg in C.REMAPS.items():
        if not os.path.exists(f'{W}/segs/{key}.mp4') or os.environ.get('FORCE') or json.dumps(seg, sort_keys=True) != (open(f'{W}/segs/{key}.sig').read() if os.path.exists(f'{W}/segs/{key}.sig') else ''):
            remap(key, seg)
    order = []
    for item in C.ORDER:
        kind = item[0]
        if kind == 'hook': order.append(f'{W}/segs/00_hook.mp4')
        elif kind == 'remap': order.append(f'{W}/segs/{item[1]}.mp4')
        elif kind == 'sweep':         # divider wipe: left of the line = item[1] (after), right = item[2] (before); line from t0 over dur (smoothstep)
            out = f'{W}/segs/sw_{item[1]}.mp4'; t0, dur = item[3], item[4]
            P = f"clip((T-{t0})/{dur},0,1)"; X0 = f"(-40+2000*{P}*{P}*(3-2*{P}))"
            sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/segs/{item[1]}.mp4', '-i', f'{W}/segs/{item[2]}.mp4', '-filter_complex',
                f"[0:v]format=gbrp[a];[1:v]format=gbrp[b];[a][b]blend=all_expr='if(lt(X,{X0}),A,B)',format=yuv420p", *ENC, out]); order.append(out)
        elif kind == 'holdfirst':     # hold the first frame of a remap segment for d seconds
            png = f'{W}/segs/ff_{item[1]}.png'; first_frame(f'{W}/segs/{item[1]}.mp4', png)
            out = f'{W}/segs/h_{item[1]}_{len(order)}.mp4'; hold(png, nfr(item[2]), out); order.append(out)
        elif kind == 'end':
            d = f'{W}/segs/end'; shutil.rmtree(d, ignore_errors=True)
            print(sh(['python3', f'{KIT}/render_end.py', W, d, str(nfr(item[1])), *C.END]).strip())
            out = f'{W}/segs/zz_end.mp4'
            sh(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{d}/%04d.png', '-vf', 'setsar=1,format=yuv420p', *ENC, out]); order.append(out)
    lst = f'{W}/segs/all.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in order))
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{W}/base.mp4'])
    nf = sh(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', f'{W}/base.mp4']).strip()
    print('base frames', nf, 'expected', nfr(C.DUR))

def rc(n): return 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))

def src_to_out(key, src_t):
    """out time (absolute) for a src time inside a remap segment, using the remap log"""
    log = json.load(open(f'{W}/segs/{key}.mp4.map.json'))
    ts = np.array([l[0] for l in log]); ss = np.array([l[1] for l in log])
    i = int(np.argmin(np.abs(ss - src_t)))
    return C.OFFS[key] + ts[i] + (src_t - ss[i])

def stage_audio():
    WAVS = {}
    def load(p):
        if p not in WAVS:
            x, r = sf.read(p); x = x.astype(np.float32); WAVS[p] = (np.stack([x, x], 1) if x.ndim == 1 else x, r)
        return WAVS[p]
    a, sr = load(C.SRC48)
    m = pyln.Meter(sr)
    r0, r1 = C.REF
    g = 10 ** ((C.LUFS - m.integrated_loudness(a[int(r0 * sr):int(r1 * sr)])) / 20)
    out = np.zeros((int((C.DUR + 1) * sr), 2), np.float32)
    for p in C.AUDIO:
        s0, s1, o0, fi, fo = p['src'][0], p['src'][1], p['at'], p.get('fi', 0.06), p.get('fo', 0.2)
        if isinstance(o0, str):        # 'seg:<key>' -> align via remap log at the piece centre
            key = o0.split(':')[1]; mid = (s0 + s1) / 2; o0 = src_to_out(key, mid) - (mid - s0)
        seg = load(p.get('wav', C.SRC48))[0][int(s0 * sr):int(s1 * sr)].copy()
        seg *= (10 ** ((p['lufs'] - m.integrated_loudness(seg)) / 20)) if 'lufs' in p else g
        n = max(1, int(fi * sr)); seg[:n] *= rc(n)[:, None]
        n = max(1, int(fo * sr)); seg[-n:] *= rc(n)[::-1][:, None]
        i0 = int(round(o0 * sr)); out[i0:i0 + len(seg)] += seg
        print(f"  audio {s0:.2f}-{s1:.2f} -> {o0:.3f}")
    th = 0.89; mk = np.abs(out) > th; out[mk] = np.sign(out[mk]) * (th + (1 - th) * np.tanh((np.abs(out[mk]) - th) / (1 - th)))
    out = out[:int(C.DUR * sr)]
    if getattr(C, 'MUSIC', None):
        mu = load(C.MUSIC)[0]; o = int(getattr(C, 'MUSIC_AT', 0) * sr); mu = mu[o:o + len(out)].copy()
        mu *= 10 ** ((getattr(C, 'MUSIC_LUFS', -19) - m.integrated_loudness(mu)) / 20)
        n = len(out); tt = np.arange(n) / sr; g = np.ones(n, np.float32); duck = getattr(C, 'MUSIC_DUCK', 0.16); r = 0.35
        for p0, p1 in C.METER_ACTIVE:
            g = np.minimum(g, np.clip(1 - (1 - duck) * np.clip(np.minimum((tt - (p0 - r)) / r, ((p1 + r) - tt) / r), 0, 1), duck, 1))
        g *= np.clip(tt / 0.3, 0, 1) * np.clip((C.DUR - tt) / 1.2, 0, 1)
        out = out + mu * g[:, None]
        mk = np.abs(out) > th; out[mk] = np.sign(out[mk]) * (th + (1 - th) * np.tanh((np.abs(out[mk]) - th) / (1 - th)))
    sf.write(f'{W}/mix.wav', out, sr, subtype='PCM_16')
    print('mix LUFS', round(m.integrated_loudness(out), 1), 'peak', round(float(np.abs(out).max()), 3))
    N = nfr(C.DUR)
    act = ','.join(f'{nfr(p0)}:{nfr(p1)}' for p0, p1 in C.METER_ACTIVE)
    sil = ','.join(f'{nfr(p0)}:{nfr(p1)}' for p0, p1 in C.METER_SILENT)
    print(sh(['python3', f'{KIT}/levels.py', f'{W}/mix.wav', str(N), f'{W}/levels.js', '--active', act] + (['--silent', sil] if sil else [])).strip())

def lane_bars(a, sr, t0, t1, n):
    mono = a.mean(1) if a.ndim > 1 else a; H = []
    for i in range(n):
        s = mono[int((t0 + (t1 - t0) * i / n) * sr):int((t0 + (t1 - t0) * (i + 1) / n) * sr)]
        d = 20 * np.log10(np.sqrt((s ** 2).mean() + 1e-12)) if len(s) else -120
        H.append(float(np.clip((d + 46) / 34, 0, 1)))
    H = np.array(H); H = np.maximum(H, 0.6 * np.convolve(H, [0.25, 0.5, 0.25], 'same'))
    return [round(float(v), 3) for v in H]

def stage_ov():
    a, sr = sf.read(f'{W}/mix.wav')
    ev = []
    for e in C.events():
        if 'from_' in e: e['from'] = e.pop('from_')
        if e['type'] == 'lane':
            gut = e.get('gutter', 0); n = int((e['rect'][2] - gut - 24) / 14)
            e['H'] = lane_bars(a, sr, e['a'], e['b'], n)
        ev.append(e)
    rank = lambda e: 3 if e['type'] in ('wipe', 'card') else 2 if e['type'] in ('caption', 'timer') or e.get('top') else 1
    ev = sorted(ev, key=rank)       # stable: captions sit above spotlights, wipes and cards above everything
    open(f'{W}/cfg.js', 'w').write('window.CFG=' + json.dumps({'frame': [1920, 1080], 'events': ev}) + ';')
    for src, dst in getattr(C, 'ASSETS', []): shutil.copy(src, f'{W}/{dst}')

def stage_render():
    fr = f'{W}/frames'; shutil.rmtree(fr, ignore_errors=True)
    sh(['python3', f'{KIT}/render_overlay.py', f'{W}/overlay.html', fr, '0', '1'])
    N = nfr(C.DUR); k = max(1, os.cpu_count() or 2); cuts = [round(N * i / k) for i in range(k + 1)]
    ps = [subprocess.Popen(['python3', f'{KIT}/render_overlay.py', f'{W}/overlay.html', fr, str(cuts[i]), str(cuts[i + 1])], stdout=open(f'{W}/r{i}.log', 'w'), stderr=subprocess.STDOUT) for i in range(k)]
    print('render pids', [p.pid for p in ps])
    if os.environ.get('WAIT', '1') == '1':
        for p in ps: p.wait()
        print('frames', len(os.listdir(fr)) - 1, 'of', N)

def stage_comp():
    out = os.path.join(os.environ.get('OUT_DIR', os.path.join(ROOT, 'out')), C.OUTNAME); os.makedirs(os.path.dirname(out), exist_ok=True)
    sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/base.mp4', '-framerate', '30', '-i', f'{W}/frames/%05d.png', '-i', f'{W}/mix.wav', '-filter_complex',
        '[0:v][1:v]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v];[2:a]apad[a]', '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-c:a', 'aac', '-b:a', '192k', '-t', f'{C.DUR:.3f}', '-movflags', '+faststart', out])
    print('->', out)

for s in stages: print('==', s); globals()['stage_' + s]()
