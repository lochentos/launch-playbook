---
name: editorial-film-edit
description: "Edit real footage (a talking head, a founder story, a product film) in a soft archival editorial style: film grain, bloom and halation, light B&W or film grade, kinetic serif-and-sans type, word-by-word captions, masks and presenter splits. Works from the user's own reference reels and the bundled style guide and layer modules. Use for new edits and final visual revisions."
---

# Editorial film edit

Assemble and refine real videos in a soft archival editorial look: the picture feels like a well-kept film print, the type moves with purpose, and inserts and archive material sit beside the speaker in splits and masks. The style adapts to any topic, presenter, duration and format. It is the look for founder stories, launch films and personal-brand reels where a plain talking head would be flat.

## Materials

- [references/style-guide.md](references/style-guide.md) - the visual grammar: composition, grain, bloom, grades, type, motion, masks, splits, sound
- [references/implementation-guide.md](references/implementation-guide.md) - how the modules in `implementation/` fit together and what each parameter does
- `implementation/` - layer modules written for an earlier reel (`engine.js` time and easing, `picture.js` WebGL film pipeline, `captions.js`, `typeLayers.js`, `split-layout.js`, `fonts.js`, `reel.css`). They are worked examples of individual layers, not a ready-to-run project, and their defaults do not replace the style guide
- **Reference reels** - start from `brand-kit/references.md` if the brand has listed videos there; otherwise ask the user for 2-4 editorial reels they want the edit to feel like. Study motion in the actual videos (frame sequences or the MP4s), since a cover image cannot show motion. This repo bundles no third-party media

## New project

The user's new footage is the content. Unless told otherwise, keep its duration, clip order, speech, pauses, aspect ratio and original sound. Choose frame rate and export settings from the source; do not upscale without a reason. For long videos, use fewer inserts and leave time to read. With no presenter or speech, adapt the composition to the action; captions and presenter splits are not needed.

Make a new transcript, source-to-programme time map, frames, captions, masks and assets for every project. Reference reels give the grammar, never the content: no copying their people, text, scenes, timelines or music. Account for cuts already baked into the source, and never reveal stray frames from an adjacent take when returning from B-roll. When moving a shot boundary, keep the absolute timing of spoken words.

Pick archival objects and metaphors that fit the new topic. CRTs, computing machines and laboratories belong to technology stories, not every video. Names, numbers, real interfaces and quotations must match the source. Clarify an unintelligible key phrase rather than inventing it.

Brand: take colours and the three font families (sans, serif, mono) from `brand-kit/brand.json` when the edit is for a company; for a personal reel, the style guide's defaults hold.

## Environment and workflow

Before promising an MP4, check access to the source, decoding of its picture and audio, export tools, the fonts, and mask processing. If an essential capability is missing, say exactly what and the minimum way to proceed; never present HTML, code or a plan as a finished video.

Work on a copy in a project folder. Briefly describe the direction, then assemble without stopping, asking only about blocking assets, decisions and permissions. Make short tests before an expensive full export: light and dark B-roll, B&W, typography, a split and a mask. Work from clean layers (source, inserts, text, masks, sound) and keep the previous version when revising.

For B-roll, use supplied assets or sources with clear usage terms, and keep provenance and credits. A Pinterest pin alone does not establish usage rights. If new illustrative shots are needed and a video model is available with an agreed budget, write detailed English prompts: subject, composition, material, light, optics, one movement, and space for text. Never present generated imagery as historical evidence, and never swap models silently. Publishing, messaging third parties and spending money never follow automatically from using this skill.

## Final result

Check the export itself: grain and text motion, both sides of every transition, mask edges, legibility at the target size, sync, sound, and no missing media, black or frozen frames, bars or stretching. Check duration, fps, dimensions, decoding and caption bounds. Contact sheets (`tools/sheet.py`) and metrics help but do not replace watching and listening. Never report an unperformed check as passed.

Deliver the MP4, an editable project with the assets used (or an exact list of external dependencies), sources and credits, and a short note on what changed and any limits. If music was added, also deliver a version without it. If only the picture changed and the duration stayed the same, keep the approved sound. Store style parameters separately from the project's media and timecodes.
