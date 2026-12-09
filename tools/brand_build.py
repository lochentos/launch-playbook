"""Turn a brand kit into the two files every scene in this repo loads.

usage: python3 tools/brand_build.py BRAND_KIT_DIR OUT_DIR

Reads BRAND_KIT_DIR/brand.json (+ the logo file and any font files it names) and writes to OUT_DIR:
  brand.css  - colour tokens (--ink, --paper, --accent ...), font tokens (--f-sans, --f-serif, --f-mono) and @font-face rules
  brand.js   - window.BRAND (name, url, product, colours, fonts) and window.brandLogo(height, colour) -> inline SVG markup
  fonts/     - copies of the font files named in brand.json, so the scene folder renders offline

Run it once per work folder. Scenes include <link rel="stylesheet" href="brand.css"> and <script src="brand.js">."""
import json, os, re, shutil, sys

kit, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
B = json.load(open(os.path.join(kit, 'brand.json')))
C = B['colors']
F = B.get('fonts', {})

def var(name): return '--' + name.replace('_', '-')

css = [':root {']
css += [f'  {var(k)}: {v};' for k, v in C.items()]
faces = []
for role in ('sans', 'serif', 'mono'):
    f = F.get(role, {})
    fam = f.get('family', '')
    stack = (f'"{fam}", ' if fam else '') + f.get('fallback', 'sans-serif')
    css.append(f'  --f-{role}: {stack};')
    for weight_style, rel in (f.get('files') or {}).items():
        if not rel: continue
        src = os.path.join(kit, rel)
        if not os.path.exists(src): print('missing font file', src); continue
        os.makedirs(os.path.join(out, 'fonts'), exist_ok=True)
        shutil.copy(src, os.path.join(out, 'fonts', os.path.basename(src)))
        w, _, st = str(weight_style).partition(' ')
        fmt = {'woff2': 'woff2', 'woff': 'woff', 'otf': 'opentype', 'ttf': 'truetype'}.get(src.rsplit('.', 1)[-1], 'woff2')
        faces.append(f'@font-face {{ font-family: "{fam}"; font-weight: {w or 400}; font-style: {st or "normal"}; '
                     f'src: url("fonts/{os.path.basename(src)}") format("{fmt}"); }}')
css.append('}')
open(os.path.join(out, 'brand.css'), 'w').write('\n'.join(faces + css) + '\n')

logo = B.get('logo', {})
def load_svg(rel):
    if not rel: return '', 1.0
    svg = re.sub(r'<\?xml[^>]*>|<!--.*?-->', '', open(os.path.join(kit, rel)).read(), flags=re.S).strip()
    vb = re.search(r'viewBox="([^"]+)"', svg)
    vb = [float(x) for x in vb.group(1).replace(',', ' ').split()] if vb else [0, 0, 100, 100]
    return svg, vb[2] / vb[3]
svg, aspect = load_svg(logo.get('file'))
mark, mark_aspect = load_svg(logo.get('mark'))

brand = dict(name=B.get('name'), url=B.get('url'), handles=B.get('handles', {}), product=B.get('product', {}),
             colors=C, roles=B.get('roles', {}), fonts={k: v.get('family') for k, v in F.items()},
             logo=dict(svg=svg, aspect=aspect, mark=mark, mark_aspect=mark_aspect, monochrome=bool(logo.get('monochrome'))))
js = f"""window.BRAND = {json.dumps(brand)};
// brandLogo(h, colour) -> inline SVG at height h px. A monochrome logo is recoloured; a full-colour logo keeps its colours.
// brandMark(h, colour) -> the icon-only mark when the kit has one, else the full logo.
function _brandSvg(src, aspect, h, colour, mono) {{
  if (!src) return '';
  const w = Math.round(h * aspect);
  let s = src.replace(/<svg\\b([^>]*?)\\s(width|height)="[^"]*"/g, '<svg$1').replace(/<svg\\b([^>]*?)\\s(width|height)="[^"]*"/g, '<svg$1');
  s = s.replace(/<svg\\b/, `<svg width="${{w}}" height="${{h}}" style="display:block"`);
  if (mono && colour) s = s.replace(/fill="(?!none)[^"]*"/g, `fill="${{colour}}"`);
  return s;
}}
window.brandLogo = function (h, colour) {{ const L = window.BRAND.logo; return _brandSvg(L.svg, L.aspect, h, colour, L.monochrome); }};
window.brandMark = function (h, colour) {{ const L = window.BRAND.logo; return L.mark ? _brandSvg(L.mark, L.mark_aspect, h, colour, L.monochrome) : window.brandLogo(h, colour); }};
"""
open(os.path.join(out, 'brand.js'), 'w').write(js)
print('brand.css + brand.js ->', out, '| colours', len(C), '| font files', len(faces), '| logo', 'yes' if svg else 'none')
