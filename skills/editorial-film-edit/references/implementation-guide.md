# Implementation guide - the layer modules

The modules in `implementation/` come from a browser-rendered reel: each frame is drawn in a page by `renderAt(t)` and screenshotted (Playwright), then encoded with ffmpeg and the sound. They are examples of individual layers. Wire them into your own page; do not expect them to run as a project.

## engine.js - time and easing

- Pure, DOM-free. Everything is a function of absolute programme time `t` in seconds
- `EASE` - linear, hold, sine, cubic, quart, expo, backOut and a damped `spring`
- `sample(keys, t)` - key tracks `[[t, value, easeName?], ...]`; the ease on a key shapes the segment arriving at it. Values can be numbers or arrays
- `posterT` - stop-motion stepping for a single layer

## picture.js - the film pipeline (WebGL)

1. `compose()` draws the current shot into a 2D "comp" canvas
2. `post(fx)` runs the WebGL passes: bright-pass and 4× downsample → separable Gaussian at quarter resolution (bloom texture) → main pass

`fx` per shot: `grade` (`clean` | `film` | `bw` | `doc` | `bw_hard`), `grainIns` / `grainOut` (amount inside and outside `grainRect`), `grainSize`, `grainColor`, `grainRect` (the region that gets the film treatment, e.g. only the insert side of a split), `film`, `age`, `bloom`, `bloomThr` (default 0.62), `halation`, `dust` (default 0), `vignette`, `blurX`, `rgb`, `flash`, `exposure`.

The comments at the top of the file explain why the grain is jittered-blob noise hashed with (cell, frame) and sampled at the weaved film position: earlier versions read as a static texture sliding over the picture.

## captions.js - spoken-word captions

Data (`captions.json`): `{ size, chunks: [{ t0, t1, y, lines: [[wordIndex...]], words: [{ w, t0, t1, accent }] }] }`. Words reveal one by one at their spoken time; a chunk keeps the position chosen at its first frame; `accent: true` sets the word in the italic serif. Build the word times from a Whisper transcript, then check every chunk by ear.

## typeLayers.js - emphasis type

Each layer: `{ id, style, text, t0, t1, x, y, size, align, color, enter, exit, words, motion, posterize, halo }`.
- `style` - display_sans, display_serif, serif_ink, sans_ink, credit, heavy, number, label_box, typewriter (and ink variants)
- `enter` - soft, blur, rise, cut, type, wipe, slam, pop, blurpop, draw, flicker; `exit` - cut, blur, fade, drift
- `words` - per-word reveal on the spoken word; `motion` - continuous drift, sway and tracking across cuts
- An EDL can set `meta.typeDefaults`, merged under every layer, so the whole reel shares one motion language

## split-layout.js - presenter splits

`splitLayout(spec, t, rect)` returns the two panels, the animated push for a split containing one presenter, and the `grainRect` so the film treatment applies only to the insert panel.

## fonts.js and reel.css

Three family stacks (`--f-sans`, `--f-serif`, `--f-mono`) shared by CSS and canvas text, so the two can never drift apart. For a brand, set them from `brand.css` (`tools/brand_build.py`).
