"""render_scene.py - render a cover or motion scene (HTML) to PNGs with Playwright.

usage:
  python3 render_scene.py PAGE.html OUT.png [--size 1920x1080] [--scale 2]           static cover (one PNG)
  python3 render_scene.py PAGE.html OUTDIR --stills 0.5,4,10 [--size ..] [--scale ..]  stills of a motion scene
  python3 render_scene.py PAGE.html OUTDIR --fps 30 [--start 0] [--end DUR]           every frame (00000.png ...)
  add --query motion=1 (or any query string) for scenes that read URL parameters, e.g. the motion cover

The page sets window.READY = true when fonts and layout are ready. Motion scenes also expose
window.renderAt(t) and window.DUR. Run several --start/--end ranges in parallel, one per CPU core,
then encode, e.g.:
  ffmpeg -framerate 30 -i OUTDIR/%05d.png -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -movflags +faststart OUT.mp4
"""
import sys, argparse, pathlib
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--size', default='1920x1080'); ap.add_argument('--scale', type=float, default=1)
ap.add_argument('--stills'); ap.add_argument('--fps', type=float, default=30)
ap.add_argument('--start', type=float, default=0); ap.add_argument('--end', type=float); ap.add_argument('--query', default='')
a = ap.parse_args()
W, H = map(int, a.size.lower().split('x'))
page = pathlib.Path(a.page).resolve()

with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = br.new_page(viewport={'width': W, 'height': H}, device_scale_factor=a.scale)
    pg.on('pageerror', lambda e: print('PAGEERROR', e))
    pg.goto(page.as_uri() + ('?' + a.query if a.query else ''))
    pg.wait_for_function('window.READY === true', timeout=30000)
    pg.wait_for_timeout(150)
    motion = pg.evaluate('typeof window.renderAt === "function"')
    clip = {'x': 0, 'y': 0, 'width': W, 'height': H}

    def shot(path, t=None):
        if t is not None:
            pg.evaluate(f'window.renderAt({t})')
            pg.evaluate('Promise.all([...document.images].map(i => i.complete ? null : i.decode().catch(() => {})))')
        pg.screenshot(path=str(path), clip=clip)

    if not motion or (not a.stills and a.out.lower().endswith('.png')):
        shot(a.out); print('wrote', a.out)
    else:
        out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
        if a.stills:
            for t in [float(x) for x in a.stills.split(',')]:
                shot(out / f'still_{t:06.2f}.png', t)
        else:
            dur = a.end if a.end is not None else float(pg.evaluate('window.DUR || 0'))
            f0, f1 = round(a.start * a.fps), round(dur * a.fps)
            for f in range(f0, f1):
                shot(out / f'{f:05d}.png', f / a.fps)
        print('ok', out)
    br.close()
