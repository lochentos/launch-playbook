"""Per-frame audio levels for the live meters in overlay labels.

usage: python3 levels.py MIX.wav NFRAMES OUT.js [--active f0:f1,f0:f1 ...] [--silent f0:f1,...]
Writes window.LV = [[b0..b4], ...], one row of 5 band levels (0-1) per frame at 30 fps.
--active frame ranges keep the meters moving even on quiet passages; --silent ranges are forced to zero
(e.g. the silent half of a before/after)."""
import json, sys
import numpy as np, soundfile as sf

wav, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
def ranges(flag):
    if flag not in sys.argv: return []
    v = sys.argv[sys.argv.index(flag) + 1]
    return [tuple(map(int, r.split(':'))) for r in v.split(',') if r]
act, sil = ranges('--active'), ranges('--silent')
x, sr = sf.read(wav); x = x.mean(1) if x.ndim > 1 else x
hop = sr / 30; edges = [60, 250, 800, 2500, 6000, 16000]
rows = []
for i in range(N):
    s = x[int(i * hop):int(i * hop + 2 * hop)]
    if len(s) < 64: rows.append([0] * 5); continue
    spec = np.abs(np.fft.rfft(s * np.hanning(len(s)))); f = np.fft.rfftfreq(len(s), 1 / sr)
    r = []
    for a, b in zip(edges, edges[1:]):
        e = spec[(f >= a) & (f < b)]; d = 20 * np.log10(np.sqrt((e ** 2).mean()) + 1e-9) if len(e) else -120
        r.append(float(np.clip((d + 10) / 50, 0, 1)))
    rows.append(r)
L = np.array(rows)
for a, b in act: L[a:b] = np.maximum(L[a:b], 0.18)
for a, b in sil: L[a:b] = 0
L = np.round(L, 3).tolist()
open(out, 'w').write('window.LV=' + json.dumps(L) + ';')
print('levels', N, 'frames ->', out)
