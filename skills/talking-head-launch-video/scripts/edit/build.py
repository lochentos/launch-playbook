"""Demo launch edit - device build: EDL -> tl.json + screen_tl.mp4 + face_tl.mp4 + mix.wav
usage: python3 build.py EDL.py SRC_DIR TAKES_DIR OUT_DIR [--skip-video] [--fresh]
  SRC_DIR    folder with the screen recording (EDL.SCREEN) and the talking-head clips (EDL.TAKE_GLOB)
  TAKES_DIR  analysis folder: faces.json, words.json and one 16 kHz mono wav per clip (same stem as the clip)
  OUT_DIR    work folder (segs/ is resumable: a piece is rebuilt only when its .key changes)
Faces/voice are explicit (clip, in, out) spans played at 1x; the face only cuts where the screen cuts.
A 75 s launch video builds in under 3 minutes on 4 cores."""
import os, sys, json, glob, subprocess, wave, difflib, re, importlib.util, numpy as np
args = [a for a in sys.argv[1:] if not a.startswith('--')]
spec = importlib.util.spec_from_file_location('edl', args[0]); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
D, TAKES_D, OUT = args[1], args[2], args[3]; os.makedirs(f"{OUT}/segs", exist_ok=True)
FPS = 30; SKIP = '--skip-video' in sys.argv; FRESH = '--fresh' in sys.argv
SCREEN = f"{D}/{E.SCREEN}"
TAKE_GLOB = getattr(E, 'TAKE_GLOB', 'DJI_*_{c}_D')          # clip id -> file stem pattern (DJI default; set it in the EDL)
NATIVE_W = getattr(E, 'FACE_NATIVE_W', 1728)                # talking-head native width (DJI 9:16 = 1728x3072)
def clip(c):
    hits = glob.glob(f"{D}/{TAKE_GLOB.format(c=c)}.[mM][pP]4") + glob.glob(f"{D}/{TAKE_GLOB.format(c=c)}.[mM][oO][vV]")
    assert hits, f"no take file for clip {c} ({TAKE_GLOB.format(c=c)}.mp4/.mov in {D})"; return hits[0]

# ---------- timeline ----------
shots = []; t = 0.0
for s in E.SHOTS:
    s = dict(s)
    if 'kind' not in s: s['kind'] = ('react' if s.get('aud', (0, ''))[1] == 'react' else 'vo') if s.get('voice') else 'music'
    dur = s['dur'] if 'dur' in s else s['face'][2] - s['face'][1]
    s['t0'] = round(t, 4); t += dur; s['t1'] = round(t, 4); shots.append(s)
TOTAL = t; NTOT = round(TOTAL * FPS)
for s in shots: s['f0'] = round(s['t0'] * FPS); s['f1'] = round(s['t1'] * FPS); s['n'] = s['f1'] - s['f0']

# ---------- screen pieces ----------
jobs = []; last_end = None; last_cam = None
for s in shots:
    s['pcs'] = []
    if s['kind'] in ('pres', 'end'): jobs.append(('black', None, None, s['n'])); s['pcs'].append(dict(f0=s['f0'], f1=s['f1'], cam=None)); continue
    if s['scr'] == 'cont':
        a = last_end; b = a + s['n'] / FPS; jobs.append(('scr', a, b, s['n'])); s['pcs'].append(dict(f0=s['f0'], f1=s['f1'], cam=last_cam, src=[a, b])); last_end = b; continue
    ws = [p[3] if len(p) > 3 else 1 for p in s['scr']]; tot = sum(ws); f = s['f0']
    for j, p in enumerate(s['scr']):
        n = round(s['n'] * ws[j] / tot) if j < len(s['scr']) - 1 else s['f1'] - f
        a, b = p[0], (p[1] if p[1] is not None else p[0] + n / FPS)
        jobs.append(('scr', a, b, n)); cam = list(E.C[p[2]]); s['pcs'].append(dict(f0=f, f1=f + n, cam=cam, src=[a, b])); f += n
        last_end = b; last_cam = cam

# ---------- face ----------
faces = json.load(open(f"{TAKES_D}/faces.json"))
def facecam(c, a, b, fz=1.0):
    """bubble crop for a run: median face centre/width, square side 2.2 x face width clamped to 1150-1500 native px (for 1728 wide)"""
    rows = [r for r in faces[c] if r[1] is not None and a - 0.6 <= r[0] <= b + 0.6] or [r for r in faces[c] if r[1] is not None]
    cx, cy, w = [float(np.median([r[k] for r in rows])) for k in (1, 2, 3)]
    sc = NATIVE_W / 1728; S = min(1500 * sc, max(1150 * sc, 2.2 * w)) * fz; k = E.FW / NATIVE_W
    return [round(cx * k, 1), round((cy + 60 * sc) * k, 1), round(S * k, 1)]
fjobs = []
for s in shots:
    if s['kind'] == 'end': fjobs.append(('black', None, None, s['n'])); s['fcam'] = None; continue
    c, a, b = s['face']; fjobs.append(('face', c, a, s['n']))
# one crop per continuous run of the same take, so the bubble never reframes inside continuous footage
run = []
for s in shots + [dict(kind='end', face=None)]:
    f = s.get('face')
    if run and f and s['kind'] != 'end' and run[-1]['face'][0] == f[0] and abs(run[-1]['face'][2] - f[1]) < 0.01: run.append(s); continue
    if run:
        cam = facecam(run[0]['face'][0], run[0]['face'][1], run[-1]['face'][2], run[0].get('fz', 1.0))
        for r in run: r['fcam'] = cam
    run = [s] if (f and s['kind'] != 'end') else []

# ---------- captions: chunk starts aligned to whisper word starts ----------
W5 = json.load(open(f"{TAKES_D}/words.json"))
def wav16(c):
    w = wave.open(glob.glob(f"{TAKES_D}/{TAKE_GLOB.format(c=c)}.wav")[0]); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def speech_bounds(c, a, b):
    x = wav16(c); sr = 16000; st = 0.05; ts = np.arange(a, b, st)
    db = np.array([20*np.log10(np.sqrt(np.mean(x[int(t*sr):int((t+st)*sr)]**2))+1e-9) for t in ts]); thr = max(-50, np.percentile(db, 95) - 26)
    idx = np.where(db > thr)[0]; return (ts[idx[0]], ts[idx[-1]] + st) if len(idx) else (a, b)
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
subs = []
for s in shots:
    if not s.get('sub'): continue
    c, a, b = s['face']; chunks = s['sub']
    ws = []
    for w in W5.get(c, []):
        if w[0] >= a - 0.08 and w[0] < b - 0.05:
            if ws and w[2].startswith('-'): ws[-1][1] = w[1]
            else: ws.append([w[0], w[1], w[2]])
    nw = [len(ch.split()) for ch in chunks]
    mine = [norm(w) for ch in chunks for w in ch.split()]; theirs = [norm(w[2]) for w in ws]
    sm = difflib.SequenceMatcher(None, mine, theirs, autojunk=False); mp = {}
    for blk in sm.get_matching_blocks():
        for q in range(blk.size): mp[blk.a + q] = blk.b + q
    starts_idx = [sum(nw[:j]) for j in range(len(chunks))]
    if ws and all(any(k in mp for k in range(i0, i0 + n)) for i0, n in zip(starts_idx, nw)):
        st = []
        for i0, n in zip(starts_idx, nw):
            k = next(k for k in range(i0, i0 + n) if k in mp); st.append(ws[mp[k]][0] - (0.25 * (k - i0)))
    else:   # fallback: spread the chunks over the speech by character count
        s0, s1 = speech_bounds(c, a, b); L = sum(len(ch) for ch in chunks); acc = 0; st = []
        for ch in chunks: st.append(s0 + (s1 - s0) * acc / L); acc += len(ch)
        print('  captions proportional for', s['id'], len(ws), sum(nw))
    for j, ch in enumerate(chunks):
        T0 = s['t0'] + max(0, st[j] - a) - 0.04
        T1 = s['t0'] + (st[j+1] - a) - 0.04 if j + 1 < len(chunks) else s['t1']
        subs.append([round(max(s['t0'], T0), 3), round(T1, 3), ch])
subs.sort()
for j in range(len(subs) - 1): subs[j][1] = min(subs[j][1], subs[j+1][0])

TL = dict(fps=FPS, N=NTOT, dur=round(NTOT / FPS, 3), PW=E.PW, PH=E.PH, FW=E.FW, FH=E.FH, subs=subs,
          shots=[{k: s.get(k) for k in ('id', 'kind', 'layout', 't0', 't1', 'f0', 'f1', 'size', 'ch', 'lab', 'badge', 'cta', 'pcs', 'fcam', 'face')} for s in shots])
json.dump(TL, open(f"{OUT}/tl.json", 'w'), indent=1)
print(f"total {TOTAL:.2f}s  frames {NTOT}  shots {len(shots)}  screen pieces {len(jobs)}  face pieces {len(fjobs)}")
for s in shots: print(f"  {s['id']:4s} {s['kind']:5s} {s['t0']:6.2f}-{s['t1']:6.2f} ({s['t1']-s['t0']:.2f})", s.get('face', ''))

# ---------- proxies (resumable) ----------
def run_(cmd): r = subprocess.run(cmd, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-800:]
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '30', '-an']
def done(o): return os.path.exists(o) and os.path.getsize(o) > 1000 and not FRESH
if not SKIP:
    cx, cy, cw, ch = E.CROP
    for j, (k, a, b, n) in enumerate(jobs):
        o = f"{OUT}/segs/s{j:03d}.mp4"; key = f"{k},{a},{b},{n}"; mf = o + '.key'
        if done(o) and os.path.exists(mf) and open(mf).read() == key: continue
        if k == 'black': run_(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"color=c=black:s={E.PW}x{E.PH}:r=30", '-frames:v', str(n), *ENC, o])
        else:
            f = (n / FPS) / (b - a)
            run_(['ffmpeg', '-v', 'error', '-y', '-ss', f"{a:.3f}", '-t', f"{b - a + 0.5:.3f}", '-i', SCREEN, '-map', '0:v:0', '-vf',
                  f"crop={cw}:{ch}:{cx}:{cy},scale={E.PW}:{E.PH}:flags=lanczos,setpts={f:.6f}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n}", '-frames:v', str(n), *ENC, o])
        open(mf, 'w').write(key); print('s', j, end=' ', flush=True)
    for j, (k, c, x, n) in enumerate(fjobs):
        o = f"{OUT}/segs/f{j:03d}.mp4"; key = f"{k},{c},{x},{n}"; mf = o + '.key'
        if done(o) and os.path.exists(mf) and open(mf).read() == key: continue
        if k == 'black': run_(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"color=c=black:s={E.FW}x{E.FH}:r=30", '-frames:v', str(n), *ENC, o])
        else:
            run_(['ffmpeg', '-v', 'error', '-y', '-ss', f"{x:.3f}", '-t', f"{n / FPS + 0.5:.3f}", '-i', clip(c), '-map', '0:v:0', '-vf',
                  f"scale={E.FW}:{E.FH}:flags=lanczos,fps=30,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n}", '-frames:v', str(n), *ENC, o])
        open(mf, 'w').write(key); print('f', j, end=' ', flush=True)
    for pre, L in (('s', jobs), ('f', fjobs)):
        open(f"{OUT}/{pre}list.txt", 'w').write(''.join(f"file 'segs/{pre}{j:03d}.mp4'\n" for j in range(len(L))))
        run_(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f"{OUT}/{pre}list.txt", '-c', 'copy', f"{OUT}/{'screen' if pre == 's' else 'face'}_tl.mp4"])
    print('\nvideo done')

# ---------- mix ----------
SR = 48000
def load(path, ch):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-ac', str(ch), '-ar', str(SR), '-f', 's16le', '-'], capture_output=True)
    return (np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768).reshape(-1, ch)
mus = load(SCREEN, 2); vox = {}
out = np.zeros((round(TOTAL * SR) + SR, 2), np.float32)
def rc(n): return (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, max(1, n)))).astype(np.float32)
def rms(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
# voice: merge contiguous spans of the same take so continuous shots have no fades inside; -19 dBFS on active samples
spans = []
for s in shots:
    if not s.get('voice'): continue
    c, a, b = s['face']
    if spans and spans[-1]['c'] == c and abs(spans[-1]['b'] - a) < 1e-3 and abs(spans[-1]['t1'] - s['t0']) < 1e-3: spans[-1]['b'] = b; spans[-1]['t1'] = s['t1']
    else: spans.append(dict(c=c, a=a, b=b, t0=s['t0'], t1=s['t1']))
for sp in spans:
    v = vox.setdefault(sp['c'], load(clip(sp['c']), 1)[:, 0]); seg = v[int(sp['a']*SR):int(sp['b']*SR)].copy()
    act = seg[np.abs(seg) > 0.01]; g = 10 ** ((-19 - rms(act if len(act) > 1000 else seg)) / 20); seg *= g
    n = int(0.03 * SR); seg[:n] *= rc(n); seg[-n:] *= rc(n)[::-1]
    p = int(sp['t0'] * SR); out[p:p+len(seg)] += seg[:, None]
# music: each continuous run normalised to -22 dBFS, then offset per mode
MODE = dict(full=0, duck=-14, react=-4, bed=-16, bedout=-16, under=-8)
LOOP = getattr(E, 'BEAT_LOOP', None)
def advance(a, d):
    """source spans for d seconds from a; inside BEAT_LOOP the bed wraps so a result can play under the outro"""
    segs = []; need = d; cur = a
    while need > 1e-3:
        lim = LOOP[1] if (LOOP and LOOP[0] - 1 <= cur < LOOP[1] + 5) else 1e9
        if LOOP and cur >= lim - 0.05: cur = LOOP[0]; lim = LOOP[1]
        take = min(need, lim - cur); segs.append((cur, take)); cur += take; need -= take
    return segs, cur
runs = []; ptr = None
for s in shots:
    if not s.get('aud'):
        ptr = None
        if runs: runs[-1]['open'] = False
        continue
    src, mode = s['aud']; d = s['t1'] - s['t0']
    a = ptr if (src == 'cont' and ptr is not None) else src
    segs, ptr = advance(a, d)
    if src == 'cont' and runs and runs[-1]['open']: runs[-1]['ev'].append((s['t0'], segs, mode))
    else: runs.append(dict(ev=[(s['t0'], segs, mode)], open=True))
for r in runs:
    a0 = r['ev'][0][1][0][0]; a1 = max(x + dd for ev in r['ev'] for x, dd in ev[1])
    G = np.clip(-22 - rms(mus[int(a0*SR):int(max(a1, a0 + 1)*SR)]), -6, 16)
    for (t0, segs, mode) in r['ev']:
        off = t0
        for (x, dd) in segs:
            seg = mus[int(x*SR):int(x*SR) + int(dd*SR)].copy() * 10 ** ((G + MODE[mode]) / 20)
            n = int(0.04 * SR); seg[:n] *= rc(n)[:, None]; seg[-n:] *= rc(n)[::-1][:, None]
            if mode == 'bedout': seg *= np.linspace(1, 0, len(seg), dtype=np.float32)[:, None] ** 1.5
            p = int(off * SR); out[p:p+len(seg)] += seg; off += dd
th = 0.85; m = np.abs(out) > th; out[m] = np.sign(out[m]) * (th + (1 - th) * np.tanh((np.abs(out[m]) - th) / (1 - th)))   # soft limiter
out = out[:round(TOTAL * SR)]
with wave.open(f"{OUT}/mix.wav", 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
print('mix done', round(len(out) / SR, 2), 's peak', round(float(np.abs(out).max()), 3))
