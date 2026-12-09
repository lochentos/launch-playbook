"""Check a sheet of creator copy before it goes out.

usage: python3 check_comments.py DRAFT.py [EXTRA_BANNED_WORD ...]
DRAFT.py defines COMMENTS = [(handle, text), ...] in sheet order, and optionally SHEET = [handles in sheet order].
Flags banned words, dashes, hashtags, @ tags, line breaks, post-like formatting, the question share, length buckets,
repeated openings and repeated 4-word phrases."""
import collections, importlib.util, re, sys

spec = importlib.util.spec_from_file_location('draft', sys.argv[1]); D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
COMMENTS = D.COMMENTS
words = ['quietly', 'quiet', 'finally', 'perfect', 'perfectly', 'best', 'seamless', 'seamlessly', 'transform', 'supercharge',
         'unleash', 'effortless', 'effortlessly', 'unlock', 'dive in', 'delve', 'elevate', 'game-changer', 'revolutionary',
         'world-class', 'cutting-edge', 'genuinely'] + sys.argv[2:]
BANNED = r'\b(' + '|'.join(re.escape(w) for w in words) + r')\b'

if getattr(D, 'SHEET', None):
    assert [h for h, _ in COMMENTS] == D.SHEET, 'row order does not match the sheet'
q, lens, issues = 0, [], 0
for i, (h, c) in enumerate(COMMENTS, 1):
    def flag(kind, extra=''):
        global issues; issues += 1; print(f'{kind:12s} row {i:3d} {h} {extra}')
    for m in re.finditer(BANNED, c, re.I): flag('BANNED', m.group())
    if re.search('[—–#]', c): flag('DASH/HASH')
    if re.search(r'@\w', c): flag('TAG')
    if '\n' in c: flag('LINE BREAK')
    if re.search(r'→|^\d[./]|\n-', c): flag('POST-LIKE')
    if len(c) >= 280: flag('TOO LONG', str(len(c)))
    q += '?' in c; lens.append(len(c))
n = len(COMMENTS)
print(f'\nquestions {q} of {n} ({100 * q / max(1, n):.0f}%, aim 35-40%)')
print(f'length <=60: {sum(l <= 60 for l in lens)}  61-180: {sum(60 < l <= 180 for l in lens)}  >180: {sum(l > 180 for l in lens)}  (aim about a third <=60)')
ops = collections.Counter(' '.join(c.lower().split()[:2]) for _, c in COMMENTS)
print('openings used 4+ times:', [(k, v) for k, v in ops.items() if v >= 4] or 'none')
grams = collections.Counter()
for _, c in COMMENTS:
    w = re.findall(r"[a-z0-9']+", c.lower()); grams.update(set(zip(w, w[1:], w[2:], w[3:])))
print('4-word phrases in 3+ pieces:', [' '.join(k) for k, v in grams.items() if v > 2] or 'none')
print(f'\n{issues} row flags')
