# Launch Playbook

A set of Claude skills for running a product launch on X and LinkedIn in-house: the hook and script, the launch video, a set of use-case videos, carousels and covers, the launch copy and thread, an AEO blog, and the copy creators post to amplify it. Everything comes out on your brand from one brand kit.

I built these skills to run launches in-house with a small team. Each one started as work I did by hand on a real launch and became a skill once it worked, and together they are one shared resource the whole team runs launches from, so the next launch takes a fraction of the time.

## The playbook

1. **Hook first** - one concept and one hook for the launch video, with most of the time spent on the first 3 seconds (`launch-hooks-and-scripts`)
2. **One launch video** - presenter-led over a teammate's screen recording (`talking-head-launch-video`), or a faceless before/after (`use-case-motion-video`)
3. **Many use-case videos** - the launch video covers several use cases, so each one gets its own short video, cut from the same recordings (`use-case-motion-video`), plus a carousel and a cover (`carousels-and-covers`)
4. **The copy** - the main post, a thread with one use-case video per post, LinkedIn (`launch-copy`) and an AEO launch blog (`aeo-launch-blog`)
5. **Creator amplification** - creators get the use-case videos as their own assets, plus quote posts, captions and comments written in each creator's own voice (`creator-amplification`, `voice-match-writer`), all pointing back to the main post

Every draft goes through `humanizer` and `structural-humanizer`, and every claim traces to `brand-kit/claims.md`.

## What it makes

Rendered from the example brand kit, with no manual design work:

![Carousel storyboard: four 9:16 cards on top, the same cards as 1:1 below](docs/example-carousel-storyboard.jpg)

![Launch cover with four UI cards around the title](docs/example-cover.jpg)

![Motion cover: the camera zooms into each card with a caption, then the end card](docs/example-motion-cover.jpg)

## Getting the best results

The pictures above come from a made-up brand with a placeholder logo and open fonts, so they show the system on a blank brand. The output lands closest to final when a brand brings two things:

- **Its own design system** - every brand element it already uses: colours and what each one is for, fonts, logo and icon mark, and the way its cards, pills, labels and end cards look. `brand-kit-setup` turns this into the brand kit every skill reads, so each render looks like the brand from the first pass
- **Reference videos** - 2 to 4 videos of the kind of motion it wants to make, listed in `brand-kit/references.md`. The video skills study their pacing, transitions and type motion and match the feel, while taking none of their content

The writing skills work the same way: 10 to 20 of the brand's best posts per channel give `voice-match-writer` a voice to match.

## The skills

| Skill | What it does |
|---|---|
| `brand-kit-setup` | Builds the brand kit every other skill reads: colours, fonts, logo, voice, claims |
| `launch-hooks-and-scripts` | Hooks, beat-by-beat scripts and on-screen headlines for launch and use-case videos |
| `talking-head-launch-video` | Script, recording sheet and timing guide, then the automated edit: face bubble, verbatim captions, labels, chapters, music, end card |
| `use-case-motion-video` | Screen recording → 15-30 s use-case video: before/after hook, spotlights, numbered steps, result, end card |
| `carousels-and-covers` | 9:16 moving carousels for X, 1:1 statics and a PDF for LinkedIn, static and motion launch covers |
| `editorial-film-edit` | Soft archival editorial look for founder stories and personal reels: grain, bloom, kinetic type, splits |
| `launch-copy` | Main post, use-case thread, LinkedIn post and comment block |
| `aeo-launch-blog` | Launch blog written to be cited by ChatGPT, Claude and Perplexity, plus the publishing checklist |
| `creator-amplification` | Quote posts, captions and comments for creators in their own voice, with a checker |
| `voice-match-writer` | Learns a voice from real posts and drafts in it, improving from every edit (founder ghostwriting) |
| `humanizer`, `structural-humanizer` | Two passes that remove AI writing tells, first the words, then the shape |

## Quick start

1. **Install** - copy the folders in `skills/` into `~/.claude/skills/` for Claude Code, or zip a skill folder and upload it as a skill in Claude. The repo also carries a `.claude-plugin/plugin.json`, so it can be installed as a plugin
2. **Brand kit** - ask Claude to run `brand-kit-setup` with your full design system, logo, fonts, best posts and 2 to 4 reference videos (see [Getting the best results](#getting-the-best-results)), or replace the example in `brand-kit/` by hand
3. **Ask for the launch** - "Write the hook and script for our launch video", "Turn these screen recordings into use-case videos", "Draft the launch post, thread and LinkedIn version"

The video and visual skills need Python 3 (numpy, soundfile, pyloudnorm, Pillow, Playwright with Chromium), Node with Playwright, and ffmpeg. The talking-head edit also uses faster-whisper and OpenCV. Each kit ships an example that renders on the example brand kit, so you can check your setup before touching real footage.

## Credits

- **Author** - Lin ([@lochentos](https://github.com/lochentos)). I developed most of this and collected it into one shared resource for the team: the playbook and creative strategy, every writing skill, and the video and visual skills
- **Shared** - a teammate set up the design system and the first build of the motion graphics skill. I refined it into the use-case video kit, using the videos I had edited by hand, then extended it into the talking-head edit, the carousels and covers, and the editorial edit
- **Third party** - the humanizer passes are distilled from [humanizer-stack](https://github.com/NulightJens/humanizer-stack) by NulightJens (MIT), building on [@blader/humanizer](https://github.com/blader/humanizer) (MIT) and Wikipedia's "Signs of AI writing" (CC BY-SA 4.0), with findings from Russell et al. 2026 (StoryScope). The viewer-psychology priors in `launch-hooks-and-scripts` build on Remy Gaskell's [content-principles](https://github.com/aiwithremy/content-principles). The bundled fonts are Inter Display and IBM Plex Mono under the SIL Open Font License (`brand-kit/fonts/LICENSE-OFL.txt`)

The skills carry no company data: they ask for your brand kit instead, and the example brand ("Acme") and its pictures are made up.

## Licence

MIT for the skills and scripts (see `LICENSE`). Third-party material keeps its own licence, as listed above.
