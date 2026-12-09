"""tl.json + CFG -> scene.html for render.js.  usage: python3 make_scene.py   (run in the render folder)
The folder holds tl.json, scene_template.html, render.js, brand.css, brand.js and fonts/ (tools/brand_build.py),
sc/ (screen_tl frames), fc/ (face_tl frames) and pip/ (hook overlay frames). Edit CFG per video."""
import json
CFG = dict(
    pipN=140, pipDir='pip', pipUntil='H3',      # hook overlay: frames in pip/, shown from frame 0 until shot H3 starts (pipN=0 = none)
    bigOpen=True,                               # face opens at punch-in size and shrinks to the small bubble by 1.0 s
    chapters=[dict(chip="1 of 2", line="Fix a rough take."), dict(chip="2 of 2", line="Rework a finished edit.")],
    copy=dict(
        badge="Acme Studio", pipTag="Processing",                                                 # product sticker + hook overlay tag
        intro=["Acme Studio,", "now in your editor.", "Plugin for macOS and Windows"],           # two title lines + pill
        outro=["Out now.", "Plugin for macOS and Windows", "→ link in the comments"],             # line + pill + mono CTA (shows from the cta shot)
        end=["Acme Studio in your editor.", "Plugin for macOS and Windows", "acme.example/studio"],
    ),
)
TL = json.load(open('tl.json'))
s = open('scene_template.html').read().replace('__TL__', json.dumps(TL)).replace('__CFG__', json.dumps(CFG))
open('scene.html', 'w').write(s); print('wrote scene.html', TL['dur'], 's', TL['N'], 'frames')
