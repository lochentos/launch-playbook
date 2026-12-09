# Style guide - soft archival editorial

The look in one line: a clean modern edit printed onto soft, living film, with type that feels set by hand.

## Composition

- **One subject per frame.** The speaker, an insert, or a word, never all three competing
- **Presenter splits** - a horizontal split with the presenter on one side and an insert on the other. The insert keeps its final crop; the presenter is re-cropped, never squeezed. The incoming panel pushes in over about 0.4 s (sine in-out), and type on that panel moves with it
- **Masks** - cut the presenter out over an archive plate or a type layer only where the mask edge is clean at full size. A visible fringe is worse than no mask
- **Breathing room** - long videos get fewer inserts and longer holds on text, so a viewer can read

## Picture

Applied after composition, as one pipeline, in this order: gate weave → softness → bloom and halation → grade → print and archive age → vignette → grain → dust (optional) → flash.

- **Grain** - fine, organic, new and independent every frame, and attached to the picture (it moves with the gate weave). Smaller in deep shadows and highlights, strongest in the mid-tones. Two octaves: fine (about 1.15 px cells) carries most of it, a coarse layer (about 2.6 px) only about 10% of the variance. A grain that looks like a static texture laid on top is the most common failure
- **Gate weave** - the picture wanders about 1 px (slow drift plus small per-frame jitter); an older print weaves a little more
- **Bloom** - only the top of the range blooms (soft knee around 0.62), from a quarter-resolution blur, added before the grade and before the grain
- **Halation** - a wide glow around highlights on darker neighbours: red-orange on colour stock, grey in B&W
- **Grades** - `clean` (speaker, modern UI), `film` (gentle warm-cool split), `bw` (light, soft, neutral B&W whose highlights roll off below paper white), `doc` (muted documentary), `bw_hard` (contrasty, use sparingly). The old-film character comes from grain, weave, flicker and halation, not from crushing the image
- **Archive age** - for archive inserts only: slight fade, softness, density breathing, flicker. Dust and scratches are optional and off by default
- **Vignette** - gentle, never a visible ring

## Type

- **Three families only** - a grotesque sans (captions, heavy words, UI), a display serif (italic accents, numerals, editorial headlines), and a mono (credits, sources, typewriter effects, code). Heavy words are a weight of the sans, not a fourth family
- **Accents** - `*word*` marks an italic serif accent inside a sans line: one or two per line at most
- **Captions** - bold white sans; words appear one by one in their final place as they are spoken (soft arrival about 0.24 s: a small rise and a light blur), lines justified across a shared width, key words in italic serif. A caption block keeps one position for its whole life, even across a picture cut, and drifts up very slowly while it is on
- **Emphasis layers** - big words timed to the spoken word: display sans or serif, numbers with a small qualifier and source line, label boxes, typewriter mono. Entrances: soft, blur, rise, type, wipe, pop; exits: cut, blur, fade, drift
- **Continuous motion** - a type layer that spans a cut keeps moving through it (drift, sway, tracking), so cuts never reset the type
- **Readability** - a soft halo rather than a hard drop shadow on busy plates; check every line at the target size on a phone

## Motion

- Everything is a pure function of programme time, so scrubbing, rendering and checking evaluate the same thing
- Ease arrivals (expo-out or a damped spring that settles with one overshoot, never a wobble); keep linear for continuous drifts
- **Stop-motion steps** (posterize) can apply to a single type layer for texture while the picture and grain keep running at full rate

## Palette

- Paper (warm off-white), ink, white, and one accent colour; a second hot accent only for a single neon or warning moment
- For a company edit, map these to `brand-kit/brand.json` (paper → `paper`, ink → `ink`, accent → `accent`)

## Sound

- Keep the original speech and pauses. Music sits well under the voice and never fights a line
- Every insert's sound is either motivated (a typewriter under typed text, room tone under archive) or absent
- Deliver a version without music whenever music is added
