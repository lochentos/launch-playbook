"""Render a carousel built from carousel.html + carousel.data.js.

usage (run in the scene folder: carousel.html, scene-kit.js, carousel.data.js, brand.css, brand.js, fonts/, assets/):
  python3 render_cards.py stills OUT [--data carousel.data.js]           end state of every card, 9:16 and 1:1 (1:1 at 2x)
  python3 render_cards.py storyboard OUT.jpg [--data ...]                 one sheet: every card's end state, 9:16 on top, 1:1 below
  python3 render_cards.py motion CARD OUTDIR [--data ...] [--times t1,t2]  9:16 frames at 30 fps for the card's DUR (or only those times)
  python3 render_cards.py linkedin OUTDIR [--data ...]                    1:1 PNGs at 2x plus one PDF for a LinkedIn document post
Encode a motion card:  ffmpeg -framerate 30 -i OUTDIR/%05d.png [-i card_audio.wav] -c:v libx264 -crf 17 -pix_fmt yuv420p [-c:a aac -b:a 192k -shortest] -movflags +faststart "X 9x16 - Card N.mp4"
"""
import argparse, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('mode'); ap.add_argument('a'); ap.add_argument('b', nargs='?')
ap.add_argument('--data', default='carousel.data.js'); ap.add_argument('--times')
A = ap.parse_args()
D = pathlib.Path.cwd()

with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])

    def open_card(n, fmt, motion=False, scale=1):
        H = 1080 if fmt == '11' else 1920
        pg = br.new_page(viewport={'width': 1080, 'height': H}, device_scale_factor=scale)
        pg.on('pageerror', lambda e: print('PAGEERROR', e))
        pg.goto((D / 'carousel.html').as_uri() + f'?card={n}&fmt={fmt}&data={A.data}' + ('&motion=1' if motion else ''))
        pg.wait_for_function('window.READY === true', timeout=30000)
        return pg

    def count():
        pg = open_card(1, '916'); n = pg.evaluate('window.CAROUSEL.cards.length'); pg.close(); return n

    def ends(out, scale11=2):
        out.mkdir(parents=True, exist_ok=True); n = count(); files = {'916': [], '11': []}
        for fmt in ('916', '11'):
            for i in range(1, n + 1):
                pg = open_card(i, fmt, scale=scale11 if fmt == '11' else 1)
                pg.evaluate('renderAt(window.END)'); pg.wait_for_timeout(80)
                f = out / f'{fmt}_{i}.png'; pg.screenshot(path=str(f)); pg.close(); files[fmt].append(f)
        return files

    if A.mode == 'stills':
        f = ends(pathlib.Path(A.a)); print('stills', sum(len(v) for v in f.values()))
    elif A.mode == 'storyboard':
        tmp = pathlib.Path(A.a).with_suffix('') ; f = ends(tmp, scale11=1)
        a = [Image.open(x).resize((360, 640)) for x in f['916']]; b = [Image.open(x).resize((360, 360)) for x in f['11']]
        s = Image.new('RGB', (380 * len(a) + 20, 640 + 360 + 60), 'white')
        for i, im in enumerate(a): s.paste(im, (20 + 380 * i, 20))
        for i, im in enumerate(b): s.paste(im, (20 + 380 * i, 680))
        s.save(A.a, quality=88); print('storyboard', A.a)
    elif A.mode == 'linkedin':
        out = pathlib.Path(A.a); f = ends(out / '_st')
        ims = [Image.open(x).convert('RGB') for x in f['11']]
        for i, im in enumerate(ims, 1): im.save(out / f'LinkedIn 1x1 - Card {i}.png', optimize=True)
        ims[0].save(out / 'LinkedIn 1x1 - carousel.pdf', save_all=True, append_images=ims[1:], resolution=144)
        print('linkedin', len(ims), 'cards + pdf')
    elif A.mode == 'motion':
        n, out = int(A.a), pathlib.Path(A.b); out.mkdir(parents=True, exist_ok=True)
        pg = open_card(n, '916', motion=True)
        times = [float(x) for x in A.times.split(',')] if A.times else [i / 30 for i in range(round(pg.evaluate('window.DUR') * 30))]
        for k, t in enumerate(times):
            pg.evaluate(f'renderAt({t})')
            pg.evaluate('Promise.all([...document.images].map(i => i.complete ? null : i.decode().catch(() => {})))')
            pg.screenshot(path=str(out / (f'st_{t:05.2f}.png' if A.times else f'{k:05d}.png')))
        print('motion', len(times), 'frames')
    br.close()
