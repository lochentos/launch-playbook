---
name: brand-kit-setup
description: "Build or update the brand kit every launch skill reads (brand.json, logo, fonts, voice.md, claims.md, references.md) from a company's design system, website, reference posts and reference videos. Run it first for a new brand, or whenever a skill says the brand kit is missing."
---

# Brand kit setup

Every skill in this repo reads one folder, `brand-kit/`. Fill it once per company and the video, visual and writing skills all come out on brand without being told the colours, fonts, voice or claims again. The more of the brand's real design system and reference material goes in, the closer the first render lands to final.

```
brand-kit/
  brand.json     colours, fonts, logo, product names, handles
  logo.svg       the wordmark (SVG)
  mark.svg       the icon mark (SVG)
  fonts/         licensed font files (woff2, otf or ttf)
  voice.md       how the brand writes
  claims.md      what this launch may claim, and the no-go list
  references.md  reference videos for the motion style
```

## 1. Ask for the sources, once

Ask in one short message for whatever is missing:

1. **Design system** - a link or file (Figma, a brand guidelines PDF, a design-system page, a CSS file) with every brand element the brand uses: colours and their roles, fonts, logo and icon mark, and how cards, pills, labels and end cards look. If there is none, the live website is the fallback
2. **Logo** - an SVG of the wordmark and of the icon mark. A PNG works for covers but not for recolouring, so ask for the SVG
3. **Fonts** - the font files, and whether the licence allows bundling them. If not, pick an open substitute (Inter, IBM Plex, Source Serif) and say which one stands in
4. **Reference posts** - 10 to 20 of the brand's best posts per channel, for `voice.md`
5. **Reference videos** - 2 to 4 videos of the motion the brand wants to make (pace, transitions, how type and product UI move), for `references.md`
6. **Claims source** - the launch page, release notes or brief that says what is cleared, plus any no-go list from engineering or legal

If nobody is around to answer, build from the website and state every assumption at the top of `voice.md` and `claims.md`. With no reference videos, the video skills use their own defaults and say so.

## 2. brand.json

Map the design system onto these roles. The names are fixed because every scene uses them as CSS variables (`--ink`, `--paper`, `--accent` ...):

| Key | Role |
|---|---|
| `ink` | text and the "problem" or "before" state |
| `paper` | light ground (off-white, not pure white) |
| `white` | cards and pills |
| `dark` | dark ground for video scenes |
| `accent` | the brand colour that marks the fix, the result, the product |
| `accent_2` | a second field colour |
| `accent_3`, `accent_3_strong` | a soft and a strong tint for a secondary lane (e.g. dialogue, notes) |
| `muted` | secondary text |
| `line` | card borders and dividers |
| `ring` | focus rings and outlines |

- **Accents are fields, never text** - check contrast: body text stays `ink` on light grounds and `white` on dark ones
- **Fonts** - three roles only (`sans`, `serif`, `mono`), each with its family, file paths by weight (`"500"`, `"700 italic"`) and a fallback stack
- **Logo** - set `"monochrome": true` when the logo is one colour, so scenes can recolour it for dark and light grounds

## 3. voice.md from reference posts

Run `voice-match-writer` on the reference posts and save its voice profile here. At minimum it records the voice in one line, the mechanics (dashes, bullets, questions, spelling, emoji), banned words, words the brand always uses, and the reference post for each format.

## 4. claims.md per launch

- **Cleared** - each claim with the exact wording to use and its source
- **No-go** - superiority claims, unpublished numbers, roadmap, pricing, internal tools, anything engineering has not confirmed
- **Partners** - their names in their own casing, what is theirs, what needs their approval

Every writing and video skill checks its copy against this file before delivering.

## 5. references.md for motion

List each reference video with a link or file and what to take from it: pace, transitions, how headlines and captions move, how the product UI is framed, the sound. The video skills read this file before the first render, study the motion in the videos themselves (frames or the MP4, since a cover image shows no motion) and match the feel. They take nothing else from a reference: no people, text, scenes, timelines or music.

## 6. Build and check

```bash
python3 tools/brand_build.py brand-kit WORK_FOLDER     # writes brand.css, brand.js and fonts/ into the scene folder
```

Render one still from `carousels-and-covers` (the cover scene) as a smoke test and read it: logo crisp, fonts loaded (not a fallback), accent used as a field, text readable.
