---
name: talking-head-launch-video
description: "Script and edit a presenter-led launch or demo video: talking-head takes recorded line by line over a teammate's screen recording, cut into a hook-first 60-80 s 16:9 video with a face bubble, verbatim captions, playback labels, chapter headers, music and a brand end card. Part A preps the recording (script, recording sheet, timing-guide video); Part B builds the edit. Scripts bundled."
---

# Talking-head launch video - script and edit

Use this when someone fronts a product demo on camera, usually re-voicing a screen recording a teammate made. Part A gets them ready to record. Part B cuts their takes over the recording into the video. The edit is automated end to end, so changes are a line in the EDL and a re-render, not an afternoon in an editor.

**Other cases**
- Nobody on camera, just the product in use → `use-case-motion-video`
- Hook and line writing in depth → `launch-hooks-and-scripts`

## 0. Sources and tools

- **Scripts** (copy this skill's `scripts/` folder into the work folder)
  - `script/` - `guide_build.py` and `guide_spec_example.py` (the timing-guide video for Part A)
  - `edit/` - `build.py`, `tx_words.py`, `faces.py`, `nod.py`, `frames.sh`, `make_scene.py`, `scene_template.html`, `render.js`, `render_all.sh`, and `edl_example.py`, whose header explains every shot key
- **Brand** - `python3 tools/brand_build.py brand-kit <render folder>` writes the colours, fonts and logo the scene uses
- **Reference videos** - `brand-kit/references.md` lists the videos the brand wants its motion to feel like. Match their pace, cut rhythm, caption style and label motion, never their content. If none are listed, ask for 2-4 before the first render
- **Claims** - `brand-kit/claims.md` decides what the lines and captions can say. Run `humanizer` and `structural-humanizer` on the lines
- **Tools** - Python 3 with numpy, OpenCV (`opencv-python-headless`) and faster-whisper, ffmpeg, Node with Playwright. Models: `faster-whisper-small` and YuNet `face_detection_yunet_2023mar.onnx` from github.com/opencv/opencv_zoo
- **Where it runs** - analysis and `build.py` run wherever the footage is (big files never have to move); frame rendering needs Playwright and Chromium

# Part A - before the camera rolls

## A1. Gather

- **The screen recording** - ask for a clean copy with the maker's mic muted, on the same timeline as the narrated one. Cross-correlate the two audio tracks to confirm the offset is about 0, so every time maps 1:1. The narrated copy gives you the terms; the clean copy gives you usable audio
- **The walkthrough** - the maker explaining what they did, often a meeting recording. Read the transcript, not only the notes: it gives the order of steps and the vocabulary
- **Launch copy and `claims.md`** - what the lines may claim
- **The presenter's voice** - earlier videos or takes; otherwise use the lines in A4 as the model

## A2. Map the footage

- Transcribe the narrated recording, make contact sheets (`tools/sheet.py`) at 1 fps and denser around each moment, and read them yourself
- **Footage map per use case** - the original playing cleanly, the action (drag, click, generate), each result playing cleanly, every production step, the finished result
- **Stable stretches** where nothing scrolls, for the hook overlay
- **Avoid** third-party names on screen, unfinished versions, and anything the walkthrough calls a dead end

## A3. Structure that worked

| Section | Length | What happens |
|---|---|---|
| Hook | 11-13 s | "So, this is the original..." over the original → "and I [did X] with this" with the tool on screen → the result plays while the presenter nods → a short remark ("Pretty good for one rough take.") |
| Intro | about 4.5 s | "Hey, I'm [name] from [company], and today we're launching [product]..." with the result ducked underneath |
| Chapter "1 of N" | 20-30 s each | Setup line → the original plays (they listen) → the action line → the result plays → a reaction → one line per production step → the final result → a reaction |
| Outro | about 5 s | Product, format, "Out now." → "To try it out, check the comments." |
| End card | 2.4 s | Logo, line, format pill, URL |

- **Original → tool → result → remark.** Show the tool, but don't explain how it works; the gap keeps people watching. This beat a teaser question
- **Two chapters are enough**, one per use case, escalating
- **Length** - aim for 70-80 s; a plan of about 70 s lands there once the edit adds breathing room

## A4. Writing the lines

- **The maker's terms in the presenter's mouth** - keep their vocabulary, drop the filler
- **A speaking voice** - first person, present tense, actions chained with "and" and "then": "I drag the clip from my timeline into the panel and then hit Generate."
- **Small, real reactions** - "Ooh, that's pretty good." "Okay, not bad at all." "Whoa." About 1-1.5 s each, on the result. Never script hype ("I love that" after "Whoa." got cut)
- **Production steps** - one line each; show enough to prove it's real
- **Close on one CTA and no question**
- **Beats, not a teleprompter** - presenters rephrase; the edit follows what they said

## A5. Timing

- Plan at **4 words per second**. Listens: an original 1-2.8 s, a result 1.7-3 s; a reaction 1.2-1.6 s; the intro 4-4.6 s
- Plan **about 10% under the target** - every line gets breathing room in the edit and listens run until the presenter nods

## A6. Deliver three things

1. **The script, in chat** - one table, `# | Sec | Say | Footage`, with section rows. Footage is the source mm:ss plus what's on screen. Listens in italics, reactions as **React:**
2. **The recording sheet** (`.md`) - a header (length, format, platform), the recording notes (A7) as four bullets, the table, and a "For the edit" list (the clean loop range for the intro and outro bed, things to keep off screen, rights to confirm)
3. **The timing-guide video** - copy `guide_spec_example.py`, rewrite the rows, then `python3 guide_build.py SPEC.py SRC.mp4 OUT.mp4`. It shows the source cut to the script, a caption bar per line, the planned audio and a running timecode. The presenter records against it, and it doubles as the first rough cut

## A7. Recording notes for the sheet

These decide how smooth the cut can be.
- **One continuous take per beat** - listen and nod, say the line, listen to the result, react, all in one clip. Separate clips made the first cut choppy
- **Nod from the first beat** - already nodding when the audio would start; a neutral nod for originals, a happier one for results
- **Headphones on with the real audio**, so the nods match the tempo
- **Half a second of quiet** before and after each line, each line said two or three times in the same clip
- **The intro in one take**, product fact included

# Part B - edit the takes

## B1. Intake

Ask once, or use these defaults and say so in the first line of the report: 16:9 1920×1080 at 30 fps, length from the script, the dark scene look, and the copy (chapter names, intro and outro text, end card line, pill and URL in `make_scene.py`).

## B2. Analyse

- **ffprobe** every file; with a narrated and a clean recording, cross-correlate their audio
- **Words** - one 16 kHz wav per take (`ffmpeg -i CLIP.mp4 -ac 1 -ar 16000 TAKES/CLIP.wav`), then `tx_words.py` with the product terms in `PROMPT`. It prints every word with its time
- **Clean reads (the hardest rule)** - takes are full of restarts and abandoned reads, and Whisper merges or drops them, so a whole-take transcript looks clean when it isn't. Before picking any span:
  - split each take at silences (10 ms RMS, gaps over 160 ms) and transcribe every phrase on its own, with a disfluent `initial_prompt` such as "Umm, so, I- I just, I just found the..."
  - use only the last complete, clean read of each line, starting after every false start
  - set cut points from the 10 ms energy around each edge, not from Whisper word times (they run 50-100 ms early); use 12 ms fades
- **Faces** - `faces.py` writes `faces.json`; `build.py` turns it into one bubble crop per continuous run
- **Nods** - `nod.py` on every listening stretch. Strong nods read 18-28, stillness 3-5. Pick result spans where the presenter is already nodding when the audio starts
- **Screen** - contact sheets plus one gridded frame of the proxy to read camera presets (cx, cy, zoom). Read the grid twice

## B3. EDL rules

Copy `edl_example.py` and edit only the EDL.

**Face and timing**
- **The face sets the clock** - each shot is `face=(clip, in, out)` at 1x; screen pieces fit inside by weight, or continue at 1x (`'cont'`)
- **Keep one take running** - listen → line → listen → reaction is one span of one take. The face cuts only where the screen cuts
- **One bubble crop per run** - a reframe inside continuous footage reads as a cut
- **Spacing** - 0.16-0.18 s before the first word, about 0.25 s after the last
- **Say each line once** - keep the later read when a line was recorded twice
- **Nod into the result** - never nodding before the audio starts, and never audio starting on someone sitting still
- **Split long lines at the pause** into two shots, each with the screen piece that matches its words
- **Show the finished result**, and give it a beat longer than feels necessary
- **Cut** tails like "I love that", question CTAs, and dead time after "Out now"

**Screen** - zoom only to make things readable (one camera preset per piece); no reframes inside continuous footage; a 4-frame dissolve only at real cuts.

**Captions, labels, badge, bubble**
- **Caption what was said, verbatim**, in chunks of 3-7 words aligned to word starts. Check every chunk against the audio by ear
- **Labels** - `orig` (dark) on originals, `res` (accent) on results, carried through the reaction
- **Badge** - the product sticker sits on the window during an action and its result
- **Bubble sizes** - `s` (280 px) default, `p` (540 px) punch-in for reactions and key lines, `L` (640 px) for the intro and outro layout

**Audio from the recording**

| Mode | Level | Use |
|---|---|---|
| `full` | 0 dB | a result or original playing |
| `react` | -4 dB | under a reaction |
| `under` | -8 dB | under a short line |
| `duck` | -14 dB | under a voice line |
| `bed` | -16 dB | intro and outro |
| `bedout` | fade | end card |

Each continuous run sits at -22 dBFS and the voice at -19 dBFS; `BEAT_LOOP` (whole bars of the result) loops under the intro and outro.

## B4. Hook and first frame

X shows the first frame as the preview, so frame 0 carries the video.
- **Big face first** - opens at punch-in size and shrinks to the small bubble by 1.0 s (`bigOpen`)
- **The label is up from frame 0** ("Original take")
- **Show the tool working** - an overlay of the product working plays over the original (`frames.sh` with a crop, `pipN` / `pipUntil` in `make_scene.py`) and fades out just before the line where the real tool appears
- **Hook layout** - no headers, window 4% larger, the intro straight after with no title card

## B5. Vertical cut (9:16)

Copy a reference reel's layout and pacing: face in the top third and screen below, or full-frame footage with voiceover and big centred captions. Drop the branding pills; the end card is plain text ("Comment KEYWORD to try it out."). Keep text out of the top 250 px and bottom 400 px.

## B6. Build and render

1. `python3 build.py EDL.py SRC_DIR TAKES_DIR OUT_DIR` writes `tl.json`, `screen_tl.mp4`, `face_tl.mp4` and `mix.wav`. Segments are cached, so re-running resumes; `--skip-video` when only captions or the mix changed
2. **Render folder** - those four outputs, the `edit/` files, and `brand.css` / `brand.js` / `fonts/` from `tools/brand_build.py`
3. `bash frames.sh [PIP_SRC PIP_IN PIP_FRAMES PIP_CROP]`, edit `CFG` in `make_scene.py`, then `python3 make_scene.py`
4. **Stills first** - `node render.js stills st 0 0.5 1.0 ...`, and read them
5. **Render** - `bash render_all.sh "OUT.mp4"` (a third argument renders a preview of the first frames). Two cores take about 15 min for a 75 s video; run it in the background

## B7. Check before showing anything

- **Stills** at 0, 0.5 and 1.0 s, each shot start + 0.5 s, each reaction, the intro, outro and end card
- **Clean reads** - transcribe a voice-only render phrase by phrase: every phrase one complete line, no restart, no repeated word
- **Nods** - already nodding at each audio start, no bubble reframes inside a run
- **Captions** match the audio word for word
- **The file** - duration and frame count, audio near -22 dBFS

## B8. Deliver and iterate

- **Name** - `<Product> <type> <len>s v<N>.mp4`, sources in `_source/<name>/` next to it; every version gets a new filename
- **Report** - what changed, the length, anything open (claims, music rights, misheard words). Short
- **Changes** - edit the EDL or `CFG` only, rebuild, re-render, bump the version
