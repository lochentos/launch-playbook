"""Contact sheet of frames from a video, 4 per row, each stamped with its time.

usage: python3 tools/sheet.py VIDEO OUT.jpg t1 t2 t3 ...
       python3 tools/sheet.py VIDEO OUT.jpg --grid t1 t2 ...     adds a 100 px grid in output pixels, for placing overlays

Read the sheet yourself before showing anyone a render: it is the cheapest check there is."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw

v, out, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
grid = '--grid' in rest
ts = [float(x) for x in rest if x != '--grid']
probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                        '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip().split(',')
VW, VH = int(probe[0]), int(probe[1])
TW = 960 if grid else 640
TH = round(TW * VH / VW)
tiles = []
tmp = os.path.join(tempfile.gettempdir(), '_sheet.png')
for t in ts:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', v, '-frames:v', '1', '-vf', f'scale={TW}:{TH}', tmp], check=True)
    im = Image.open(tmp).convert('RGB'); d = ImageDraw.Draw(im)
    if grid:
        k = TW / VW
        for x in range(0, VW, 100):
            d.line([(x * k, 0), (x * k, TH)], fill=(255, 60, 60) if x % 500 == 0 else (150, 70, 70)); d.text((x * k + 2, 2), str(x), fill='yellow')
        for y in range(0, VH, 100):
            d.line([(0, y * k), (TW, y * k)], fill=(255, 60, 60) if y % 500 == 0 else (150, 70, 70)); d.text((2, y * k + 2), str(y), fill='cyan')
    d.rectangle((0, 0, 62, 16), fill='white'); d.text((3, 3), f'{t:.2f}s', fill='red')
    tiles.append(im)
cols = min(2 if grid else 4, len(tiles))
rows = (len(tiles) + cols - 1) // cols
s = Image.new('RGB', (TW * cols, TH * rows), 'black')
for i, im in enumerate(tiles): s.paste(im, ((i % cols) * TW, (i // cols) * TH))
s.save(out, quality=88)
print(out, len(tiles), 'frames')
