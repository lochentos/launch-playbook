"""Render the brand end card to PNG frames.
usage: python3 render_end.py WORK_DIR OUTDIR NFRAMES "product label" "one line" "url" [light|dark|white]
WORK_DIR holds end_card.html, brand.css, brand.js and fonts/ (build.py copies them there)."""
import pathlib, sys, urllib.parse
from playwright.sync_api import sync_playwright

work, out, N = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]), int(sys.argv[3])
label, line, url = sys.argv[4:7]
theme = sys.argv[7] if len(sys.argv) > 7 else 'light'
out.mkdir(parents=True, exist_ok=True)
q = urllib.parse.urlencode({'theme': theme, 'label': label, 'line': line, 'url': url})
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto((work / 'end_card.html').as_uri() + '?' + q)
    pg.wait_for_function('typeof window.renderAt === "function" && document.fonts.status === "loaded"')
    for i in range(N):
        pg.evaluate(f'window.renderAt({i / 30})'); pg.screenshot(path=str(out / f'{i:04d}.png'))
    br.close()
print('end card', N, 'frames')
