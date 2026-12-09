---
name: carousels-and-covers
description: "Make explainer carousels (9:16 moving cards with sound for X, 1:1 statics plus a PDF for LinkedIn) and 16:9 covers (feature launch covers, a 30 s corner-zoom motion cover, partner case study covers, cover loops) from abstract UI cards on a brand ground. Content in a small data file, brand from the brand kit, render scripts bundled."
---

# Carousels and covers

Two formats built from the same visual language: abstract UI elements (white cards, pills, lanes with live bars, connectors) on a soft paper ground, with the brand accent marking the fix and ink marking the problem. No product screenshots needed, so they ship on launch day even before the final UI is captured.

- **Carousels** teach one workflow in about 4 cards. X gets 9:16 cards that move, with sound; LinkedIn gets the same cards as 1:1 PNGs plus one PDF
- **Covers** are 16:9 key art for a feature launch, a case study or a listing: a static PNG, a 30 s motion cover that zooms into each card, or a short loop

## 0. Kit

Copy `kit/` into a work folder, then `python3 <repo>/tools/brand_build.py <brand-kit> <work folder>` to add `brand.css`, `brand.js` and the fonts.

For the 9:16 motion cards and the motion cover, read `brand-kit/references.md` first and match the build-ins, camera moves and pace of the reference videos, never their content.

- `scene-kit.js` - shared helpers: ground with grain and one accent cone, UI cards, lanes with live bars (`problem`, `fix`, `field`, `soft`), callouts on a picture (dot, leader, pill), icons, build-ins (pop, blur-in, rise-in, reveal)
- `carousel.html` + `carousel.data.js` - one card per page load (`?card=N&fmt=916|11[&motion=1]`); the data file holds the series name, the CTA and every card
- `render_cards.py` - `storyboard`, `stills`, `motion`, `linkedin` (1:1 PNGs at 2x plus the PDF)
- `cover.html` + `cover.data.js` - the static cover, and the motion cover with `?motion=1`
- `render_scene.py` - one PNG (`--scale 2` for 3840x2160), `--stills`, or every frame (`--fps 30 --start --end`), with `--query motion=1`
- `assets/` - two neutral example pictures so the examples render straight away

Needs Python 3 with Playwright (Chromium) and Pillow, plus ffmpeg.

## 1. Shared look

- **Ground** - the brand's paper colour with light grain, plus one soft accent cone from the bottom left. One cone per composition
- **Colour roles** - accent = the fix, the product, highlights; ink = the problem; `accent_2` and `accent_3` as fields. Accents are fields, never text
- **UI cards** - white, 16-18 px radius, a light border, a soft shadow, a header row with an icon, a title and a grey chip ("Any video", "One click")
- **Type** - hierarchy by size; bold key phrases with one stressed word in italic (`*word*` in the data) on carousel titles
- **Keep it clean** - a few bars in a lane read better than a full waveform; chips never sit on top of bars or text
- **Copy** - sentence case, short declaratives ending in a period, no em dashes, no rhetorical questions, partner names in their own casing

# Part A - carousels

## A1. Card anatomy (both formats)

- **Top left** - accent chip naming the series
- **Top right** - counter "01 / 04"
- **Headline** - a number plus the headline; card 1 has the title instead
- **Picture** - the clip window, playing on every 9:16 card
- **UI card** - lanes, pills and chips that explain what the picture can't
- **Eyebrow line** - "Why", "How" or "Result" in muted grey, then one plain sentence
- **Bottom** - logo centred, "Swipe →" on every card but the last; the last card carries the try-it line

## A2. Story that worked

| Card | Job | 9:16 length |
|---|---|---|
| 1 Title | Tells the problem on its own, as cause and effect | 7 s |
| 2 "01" Problem | Why the usual options fail | 6 s |
| 3 "02" Fix | Run it through the product; the swipe shows before → after on picture and lanes | 8 s |
| 4 "03" Result | What you end up with, plus a "Try it on ..." line | 8 s |

- **Card 1 must work alone** - cause and effect, not a label. A lane plus a label alone did not read; a callout on the picture plus a problem lane "Added anyway" did. Open on action
- **No product shots** - show the fix as an abstract motion graphic (the problem lane swiped into a fixed lane, the good layer "Kept")
- **Card 4** - a short result sentence, then the try-it line

## A3. Layout rules

- **Titles** - 2-3 balanced lines (`text-wrap: balance` is on). Four lines read as too long
- **1:1** - picture and UI card side by side, every container sized from its content, so no chip touches an edge
- **Cut extra lines** - no sub-line on the title card when the title already says it, no partner tags in captions

## A4. Motion (9:16)

- **First frame** - X shows it as the preview, so the headline and the picture are on screen from frame 0; only secondary elements build in
- **Build-ins finish by about 3 s** - pops 0.4 s, rises 0.7 s, blur-ins 0.6 s, chips staggered 0.15-0.4 s apart
- **The swipe** - an accent diagonal crosses the picture and the UI card together in about 0.8 s (clipped to that region, never over the headline). Behind it the picture switches to the fixed take and the lanes change. Switch the audio in a pause in speech, behind the swipe
- **Sound** - each card plays its clip's own audio, 0.04 s fade in and 0.3 s fade out (cut with ffmpeg at the same times as the picture)

## A5. Footage

- **Clean clips first** - the before and after versions without graphics. Ask for them
- **Only a finished edit?** Export the picture windows as numbered frames, point `picture.frames` (and `picture.afterSeq.frames`) at them with their fps and count, and cut the audio from the same edit at the same times
- **Check which model or tool a clip came from** before putting it under a title that names one
- **Statics** use clean stills with the callouts drawn on them

## A6. Render

```bash
python3 render_cards.py storyboard board.jpg          # every card's end state, 9:16 on top, 1:1 below
python3 render_cards.py motion 3 frames3 --times 0,3.4 # check stills of one card's motion
python3 render_cards.py motion 3 frames3              # all frames, then encode with its audio (command in the file header)
python3 render_cards.py linkedin final                # 1:1 PNGs at 2x + "LinkedIn 1x1 - carousel.pdf"
```

# Part B - covers

## B1. Feature launch cover (static)

A small spaced kicker over a big centred two-line title, with 3-4 UI cards around it, each showing one part of the feature working on real content (lanes, a list with chips, export pills). They don't have to sit in the corners; balance matters more.

## B2. Motion cover (about 30 s, 16:9)

- **0-1.2 s** - the full cover; the cards rise in one by one within the first second
- **Each card** - the camera eases in (about 0.9 s) and holds (about 4.6 s) while everything else dims. A caption block sits on the opposite side: an accent "1 of 4" chip, an 88 px two-line headline with one word marked in the accent (the mark wipes in), and a short sub line
- **The card plays while the camera is on it** - bars move, list rows light up in turn, pills pop
- **Then** back to the full cover, then the end card: logo, a white pill with the accent product chip and one line, the URL
- **Captions** - one benefit per card, short: "Keep the take you liked.", "Ready to post."
- **Render** - stills first (`--stills 0.6,4,9.5,15,21,26.5`), then frames in parallel ranges (one process per core), then H.264 crf 17

## B3. Partner case study cover (static)

- **Centre** - only the lockup: brand logo, a thin grey ×, and the partner wordmark at about 75% of the logo height on the same baseline (`lockup` in `cover.data.js`)
- **Around it** - the partner's use cases as UI cards, in the partner's own terms
- **One partner accent only**; partner stats waiting on approval stay off

## B4. Cover loop (listing or announcement)

A dark grainy ground with blurred bars drifting, the logo and a partner wordmark separated by a thin rule, one line under them. Every moving element repeats over the loop length, so the last frame flows into the first.

# Workflow (both formats)

1. **Brief** - product, the one message, footage or real content to show, claims source, formats. Ask once; if nobody answers, assume X 9:16 + LinkedIn 1:1 for carousels and 16:9 at 3840x2160 for covers, and say so
2. **Concept first** - carousels: per card the headline, what's on the picture, what's in the UI card, the eyebrow line and the motion with times, plus captions, a claims check and open questions, then the storyboard sheet. Covers: the layout and, for motion, the beat list. Wait for a go before rendering motion
3. **Data** - copy the example data file and rewrite the content
4. **Stills** in every format before any motion render, and read them
5. **Motion** - frames in parallel, audio per card, H.264 crf 17, AAC 192k, faststart
6. **Verify** - frame 0 and the end state of every MP4, durations, audio present, nothing clipped at the edges, chips not on bars or text, claims against `brand-kit/claims.md`
7. **Deliver** - version folders (`v1/`, `v2/`...) and a `FINAL - ready to post/` folder with the files and `Captions.md`. Each concept doc starts with "What changed from v<N-1>". Write captions with `launch-copy`, then the humanizer passes; links go in the comments
