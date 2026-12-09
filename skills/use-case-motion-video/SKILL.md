---
name: use-case-motion-video
description: "Edit a screen recording of a product in use into a short faceless 16:9 use-case video: a 5-7 s hook (before/after wipe, pain vs product, or problem → diagram), numbered how-to steps with spotlights and callouts, the result playing, music bed and a brand end card. One launch video becomes a set of these for the launch thread and for creators. Portable build kit, brand from the brand kit."
---

# Use-case motion video

Use this to turn screen recordings of a product being used into short use-case videos: a hook that shows the value, the how-to, the result, the end card. On a launch, one recording session becomes a whole set of them, one per use case, posted in the launch thread and handed to creators as their own assets (see `creator-amplification`).

**How this was built** - the first videos were edited by hand, then the edits that worked were turned into this kit, so a new use-case video takes minutes instead of hours. The rules below are what survived several rounds of review.

## 0. Read first

- **Brand** - the build reads `brand-kit/` (colours, fonts, logo, icon mark). No kit yet? Run `brand-kit-setup`
- **Reference videos** - `brand-kit/references.md` lists the videos the brand wants its motion to feel like. Match their pace, transitions and type motion in the hook and the steps, never their content. If none are listed, ask for 2-4 before the shot list
- **Copy** - hooks and captions from `launch-hooks-and-scripts`; claims only from `brand-kit/claims.md`; run `humanizer` on any on-screen line that comes in long
- **Kit** (in `kit/`)
  - `build.py` - the whole build: brand, base picture, audio mix, overlay, render, composite
  - `remap.py` - time remap (holds, ramps) with a virtual camera on the native recording
  - `levels.py` - per-frame audio levels for the live meters in labels
  - `overlay.html` + `render_overlay.py` - the graphics overlay (all builders below), rendered to transparent frames
  - `end_card.html` + `render_end.py` - the brand end card
  - `example_config.py` - a worked job to copy
  - `tools/sheet.py` at the repo root - contact sheets and grid sheets for placing markers
- **Needs** Python 3 with numpy, soundfile, pyloudnorm, Pillow and Playwright (Chromium), plus ffmpeg

## 1. Working with the requester

- **Shot list and hook stills first** - one still per beat, and wait for a go before rendering
- **Apply feedback exactly** - reviewers usually go through the whole video, list changes, and say the rest is fine. Change only what they named; never redesign approved parts
- **Version every change** - `<Feature> <type> <length>s v<N>.mp4`; add "- no music" until the music bed is in
- **Check before sending** - stills at every beat and the audio level per second, and say plainly that nobody has listened yet

## 2. Hooks that got approved

Rules for every hook:
- Done in 5-7 s, then straight into the steps
- Real product UI, one thing to look at per beat
- Problem, then product, then result
- No speed ramp through unrelated UI inside the hook; cut or freeze a frame instead

**A. Before/after wipe** (`example_config.py`)
- 0-2 s the "before" clip, spotlight on the subject, a big ink pill naming the problem ("No sound", "Before"), large white text "From this."
- A white line with a round knob sweeps left to right in about 1.1 s and reveals the same picture fixed; the pill flips to the accent colour with the product name as the line passes
- Large white text "To this, in seconds." and a short callout on the result while it plays, then the steps
- Same picture both sides: find the time offset between the before and after takes, build both as remaps with the same camera, and the `sweep` ORDER item blends them

**B. Problem, product diagram, use cases** (bundles)
- 0-3 s the real UI showing the problem, with a callout and a problem line that frames the want and the block ("You want to change one sound. It's locked in the mix.")
- Zoom the frame out into a node on the paper ground: problem node → link → product panel with an accent pill → curved branches to numbered white cards (title plus a real UI crop)
- A heading that answers and names the product; complete by about 5 s, hold 2 s, then chapters in the same order and numbering as the cards

**C. Pain vs product** (comparisons)
- Frame 0: "This is you." as huge white text over the manual workflow
- The slow way at normal speed, then a ramp through the rest, with a pill naming the old way and an hours timer
- Transition: dim, huge "This could be you." with the accent product pill big in the middle, which then travels to the corner (`pillmove`)
- Product beat: a caption on where it runs and a seconds timer
- Hide third-party brands (crop logos, sidebars, URLs), never name them, label the side generically

## 3. Focus markers on every beat

Highlights made the biggest difference in review.
- **Spotlight** - dim outside a rounded rect, a ring on what is being clicked or changed
- **Pulse** on clicks, **flash** on pressed buttons, **callout** (dot, leader, accent pill) on results
- **Step pills bright** - numbered white pill; captions render above the spotlight, never dimmed with it
- **Hold callouts** at least about 2 s
- **Hook text large** - 130-190 px white with shadow, not pills
- **Chapters** - full-frame accent card with number chip and title (about 1.1 s), then the numbered pill stays on screen for the whole chapter
- **Zoom on results** - the virtual camera moves onto the new result, holds about 2.5 s, then eases back
- **Let results play** - about 5 s of the final result with sound, no grey-out; tag result tracks at the bottom instead
- **Skip variations** - if the final result was replaced or improved, show input, generate, result; not every take

## 4. Copy

- Sentence case, a period, no em dashes, no exclamation marks
- No rhetorical questions: turn questions into statements ("From this." / "To this, in seconds.")
- The problem line states the want and the block; the answer line names the product
- Callouts short: "New sound.", "Search by keyword.", "Add each one."
- Claims verifiable: timers from measured times; a figure someone else sets (a "3 h" library timer) gets flagged; no hype ("infinite control" became "full control"); "in seconds" only when the measured time is about 3-10 s

## 5. Sound and music

- **Product sound** - recording audio only, each piece loudness matched (about -16 LUFS), raised-cosine fades
- **Music bed** - only a supplied, cleared track, at about -19 LUFS, ducked to 0.16 under product sound with 0.35 s ramps, soft limiter after the mix (`MUSIC`, `MUSIC_AT`, optional `MUSIC_LUFS`, `MUSIC_DUCK`)
- **Music offset** - check the track's envelope and avoid quiet breakdowns
- **Replacing one sound** - match a better clip's picture to the recording frame by frame and its envelope to the recording, then swap that span with 30-40 ms crossfades

## 6. Build

**Work folder**
```
work/
  myjob_v1.py          (copied from kit/example_config.py)
  brand-kit/           (or set BRAND_KIT=/path/to/brand-kit)
  rec/                 the screen recordings + a 48 kHz wav of each:  ffmpeg -i rec/x.mp4 -vn -ac 2 -ar 48000 rec/x48.wav
```

**Run** from the work folder: `python3 <repo>/skills/use-case-motion-video/kit/build.py myjob_v1 [brand base audio ov render comp]` (default: all). The MP4 lands in `out/` (or `OUT_DIR`). A 14 s video builds in about 2 minutes on two cores.

**Config fields** (see `example_config.py`)
- `SRC`, `SRC48`, `OUTNAME`, `LUFS`, `REF` (a source span used as the loudness reference), `DUR`
- `REMAPS` - per segment `src`, `knots` `[out_s, src_s]` and `cam` `[t, [x, y, w]]` in native px
- `ORDER` - `remap`, `holdfirst` (freeze a segment's first frame), `sweep` (after, before, t0, dur), `end`
- `OFFS`, `AUDIO` (`src`, `at` or `'seg:key'`, `wav`, `lufs`, `fi`, `fo`), `METER_ACTIVE`, `METER_SILENT`
- `MUSIC` and `MUSIC_AT`, `ASSETS` (images copied next to the overlay), `END` (label, line, URL, optional theme), `events()`

**Overlay builders** (`events()` entries, by `type`): logo, title, label, veil, caption, callout, wipe, divider, lane, gen, tag (big, small, anchor l/c/r, icon mute or brand), img (keys move and shrink), cursor, flash, dim, spot, pulse, sweep, timer, mock, bigtext, card, pillmove, link (straight or curved connectors), html. Draw order: captions, timers and `top` events sit above spotlights; wipes and cards above everything.

**Measuring** - `tools/sheet.py VIDEO grid.jpg --grid t1 t2 ...` gives a 100 px grid in output pixels to place markers; frame differences find cuts; per-frame correlation aligns two takes.

**Speed** - after a copy or caption change, re-run only `ov render comp`. Remaps are cached by their settings; `FORCE=1` rebuilds them.

**Gotchas**
- Very fast ramps over long 4K spans read a lot of frames: cut instead of ramping past about 20x
- Camera boxes stay inside the frame (`remap.py` clamps them)
- The recorded cursor is baked in: no overlay cursor except a deliberate drag animation
- Some editors jump pages or move panels after an action: freeze a clean frame instead
- Third-party app logos only from the owner's official assets, and only where you may use them
- Say which font rendered if the brand font was not available
