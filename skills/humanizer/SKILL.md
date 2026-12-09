---
name: humanizer
description: "Surface pass for removing AI writing tells from outward-facing copy - vocabulary, punctuation, phrasing, hype language. Run on any draft before publishing, then run structural-humanizer."
---

# Humanizer (pass 1 of 2)

This is the **surface pass**: words, phrasing, punctuation. Run it on any outward-facing draft - blog post, newsletter, landing page, PR, social copy - then run `structural-humanizer` for the discourse shape.

Surface editing alone is not enough. In the StoryScope study (Russell et al. 2026), running AI text through a professional span-level rewriter moved detection by only 1.6 points, while structure alone detected AI text at 93.2% F1. The word layer is also decaying on its own as models change their habits. Do both passes.

## Order of passes

1. **`humanizer`** - words, phrasing, punctuation (this skill)
2. **`structural-humanizer`** - discourse shape, arc, specificity
3. **Voice layer** - `brand-kit/voice.md` (or a voice profile from `voice-match-writer`), plus `aeo-launch-blog` for owned long-form

The voice layer goes last and it **wins on any conflict**. Passes 1 and 2 remove signal that should not be there; the voice layer adds signal that should. Two common conflicts, both resolved in favour of the voice layer:

- This skill flags bold-label vertical lists. Many house styles prescribe bold lead-ins on bullets. Keep them for genuine lists of parallel items, but do not turn ordinary prose sections into a stack of labels - that is the version of the tell that is real
- A phrase this skill calls hype ("best-in-class", say) may be explicitly allowed for one channel in the house voice. The house voice wins there

## The four mechanical tells

Ranked by what readers actually flag, from a 3.2M-post Reddit analysis.

1. **Em dash** - the single most-cited writing tell, above any vocabulary word. Use a comma, a period, or parentheses. Do not swap in a colon as a disguise. A spaced hyphen ( - ) also satisfies this
2. **"It's not just X, it's Y"** - the negate-then-assert cadence, including "not only X but Y" and "those aren't the goal, they're...". Lead with the real claim and drop the negation, which is almost always inflating a thin point
3. **Hype vocabulary** - transform, supercharge, unleash, effortlessly, unlock, dive in, delve, elevate, game-changer, revolutionary, world-class, cutting-edge, seamless, in today's fast-paced world. Replace with what the thing literally does: "cuts the export step from four clicks to one"
4. **Sycophancy and signposting** - "Great question", "I hope this helps", "In conclusion", "In summary". Start on the point and end on the point

## Content tells

- **Inflated significance** - stands as, serves as, is a testament to, marks a pivotal moment, underscores its importance, reflects broader, setting the stage for, evolving landscape, leaves an indelible mark. Cut the puffery and state the fact
- **Superficial -ing analyses** - highlighting..., ensuring..., reflecting..., contributing to..., showcasing.... Participle phrases tacked on the end to fake depth. Delete or turn into a real clause with a subject
- **Vague attribution** - "industry reports", "experts argue", "observers have noted". Name the source, the date and the claim, or cut it
- **Copula avoidance** - serves as, stands as, boasts, features, offers, where "is" or "has" would do
- **Rule of three** - forced triples to sound comprehensive. Real triples that are factually three items are fine. Rhetorical ones are a tell
- **Elegant variation** - cycling synonyms for the same subject across consecutive sentences. Repeat the noun
- **False ranges** - "from X to Y" where X and Y are not on a scale
- **Formulaic challenge sections** - "Despite these challenges...". Say what actually happened
- **Generic positive conclusions** - "exciting times ahead", "a major step in the right direction". End on a fact or an action
- **Filler and hedging** - "in order to", "at this point in time", "it is important to note that", "could potentially possibly"

## Mechanics

- No em dashes
- No curly quotes
- No emoji in headings or bullets
- Sentence case in headings, not Title Case
- Boldface only where the emphasis is load-bearing

## The soul check

Removing tells is half the job. Copy that passes every check and still says nothing has not been de-slopped, it has been sanded. Before publishing, check:

- **Uniform sentence rhythm** - every sentence landing at roughly the same length. Vary hard: a four-word sentence next to a forty-word one
- **Formulaic section shape** - every section built claim, three supports, mini-conclusion. If the sections are interchangeable in shape, rebuild some
- **Polished but empty** - no checkable specific anywhere. Add the number, the version, the limit, the real name
- **No point of view** - nothing the writer actually thinks. A stated opinion, an admitted limitation, or a named mistake is the cheapest human signal there is

One caution on emotion: name feelings plainly ("honestly, this one stung") rather than performing them through the body ("a knot in my stomach", "my chest tightened"). Embodied-emotion rendering is the single largest AI tell in the study. `structural-humanizer` covers this in full.

## Scanner

If you install humanizer-stack (github.com/NulightJens/humanizer-stack), its deterministic scanner catches the mechanical subset only, roughly half the surface tells:

```bash
python3 humanizer-stack/scripts/copy_scan.py draft.md
python3 humanizer-stack/scripts/copy_scan.py --strict draft.md   # exit 1 on any hit
```

Mark a line `copy-ignore` to suppress an intentional usage. Cadence, formulaic shape and empty-but-polished filler are invisible to it.

## Attribution

Distilled from [humanizer-stack](https://github.com/NulightJens/humanizer-stack) by NulightJens (MIT), which builds on [@blader/humanizer](https://github.com/blader/humanizer) (MIT), [vibecoded-design-tells](https://github.com/jcarterjohnson/vibecoded-design-tells) by jcarterjohnson (MIT), and Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) maintained by WikiProject AI Cleanup (CC BY-SA 4.0). Check that repo's ATTRIBUTION.md for share-alike obligations before redistributing this material.