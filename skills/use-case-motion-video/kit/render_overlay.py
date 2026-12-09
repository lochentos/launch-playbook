"""Render an overlay HTML (window.renderAt(t) -> bool) to transparent PNG frames at 30 fps.
Frame size follows window.FRAME = [w, h] when the page sets it (graphics.html does), else 1920x1080.
usage: render_overlay.py PAGE.html OUTDIR START END        frame range, END exclusive
       render_overlay.py PAGE.html --stills OUTDIR t1 t2 ...
Invisible frames become links to blank.png (rendered at t = -10, must be fully transparent).
Run several ranges in parallel (one process per CPU core)."""
import sys, os, pathlib
from playwright.sync_api import sync_playwright

FPS = 30
page_path = pathlib.Path(sys.argv[1]).resolve()
stills = sys.argv[2] == '--stills'
args = sys.argv[3:] if stills else sys.argv[2:]
out = pathlib.Path(args[0]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
    pg.goto(page_path.as_uri())
    pg.wait_for_function('typeof window.renderAt === "function" && document.fonts.status === "loaded"')
    fr = pg.evaluate('window.FRAME || [1920, 1080]')
    if list(fr) != [1920, 1080]: pg.set_viewport_size({'width': int(fr[0]), 'height': int(fr[1])})
    blank = out / 'blank.png'
    if not blank.exists():
        pg.evaluate('window.renderAt(-10)')
        pg.screenshot(path=str(blank), omit_background=True)
    if stills:
        for ts in args[1:]:
            t = float(ts); pg.evaluate(f'window.renderAt({t})'); pg.evaluate('Promise.all([...document.images].filter(i=>i.offsetParent!==null).map(i=>i.decode().catch(()=>{})))')
            pg.screenshot(path=str(out / f'still_{t:06.2f}.png'), omit_background=True)
    else:
        for i in range(int(args[1]), int(args[2])):
            vis = pg.evaluate(f'window.renderAt({i / FPS})'); pg.evaluate('Promise.all([...document.images].filter(i=>i.offsetParent!==null).map(i=>i.decode().catch(()=>{})))')
            fn = out / f'{i:05d}.png'
            if fn.exists() or fn.is_symlink(): fn.unlink()
            if vis: pg.screenshot(path=str(fn), omit_background=True)
            else: os.symlink('blank.png', fn)
    br.close()
