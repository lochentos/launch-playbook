---
name: structural-humanizer
description: "Structural pass for removing the discourse-level AI tells that survive surface editing - stated lessons, tidy single-track arcs, vague reference, shape convergence. Run after humanizer, before the voice layer."
---

# Structural humanizer (pass 2 of 2)

The `humanizer` skill fixes words. This one fixes shape. They are different jobs, run in that order.

**Why this layer matters more.** StoryScope (Russell et al. 2026) classified 61,608 stories from humans and five LLMs using discourse-level features alone, with every style feature withheld, and detected AI text at 93.2% F1. Running the AI text through a professional span-level rewriter - functionally a very good surface humanizer - dropped detection by 1.6 points. The durable fingerprint is structural, and structural tells need structural rewrites.

## The trap

Do not trade one default for another. The study's deepest finding is convergence: all five models sit in one tight region of structural space while humans are dispersed. Rarity is the human signal.

So: **pick one or two interventions per piece, vary them across pieces, and be able to say why this piece got this shape.** If every post now opens mid-scene and ends unresolved, that is a new detectable cluster. Never run the whole menu at once.

## Method

Audit the outline, not the prose. Structural tells hide from prose-level reading, which is exactly why they survive a surface pass.

1. **Extract the skeleton** - beats in order, where the point is stated and how many times, what resolves, tangent count, named versus vague references, section shapes
2. **Run the six audits against the skeleton**, one at a time. Aspect-based checking found 95% of issues against 68% for one combined pass
3. **Choose one or two interventions**, genre-appropriate and different from the last piece
4. **Rewrite structurally** - move sections, cut codas, delete restatements. Do not polish sentences, that is pass 1's job
5. **Scan**, then check the trap: if the fix looks like yesterday's fix, vary it

## The six audits

Rates are human versus AI from the study.

1. **Theme explicitness** - AI states its lesson. Narrator explains the theme 77% against 52%. In copy this is the takeaway sentence, the thesis restated at the end of every section, every example dutifully interpreted. **Fix:** state the point once, where it lands hardest, and cut every restatement
2. **Structural tidiness** - AI runs single-track with everything resolved. Humans digress and leave threads open. **Fix options:** one tangent that only obliquely relates, one question raised and explicitly not answered, or stop before the resolution
3. **Emotion mode** - the largest gap in the study. AI performs emotion through the body 81% against 38%; humans name it plainly (29% against 8%). **Fix:** say the feeling. Reserve embodied detail for the one moment that earns it. Yes, this inverts "show don't tell", which is now a machine signature
4. **Reference specificity** - humans name real things (47% against 24%); AI stays at vague allusion. **Fix:** "a popular DAW" becomes "Ableton". "Recently" gets a date. Add the version, the limit, the price, the number
5. **Reader engagement** - humans acknowledge the reader (direct address 28% against 7%). Marketing copy already uses "you" constantly, so the transferable move is acknowledging the writing itself: "if you tried this in July and bounced", "skip this if you already use the API". A spice, not a base
6. **Shape convergence** - does this piece have the same skeleton as the last three? Same opener, same arc, same closer? Compare before publishing, and break the pattern

For short nonfiction the audits that transfer most cleanly are 1, 3, 4 and 6. Structural moves like tangents and time jumps need room.

## Intervention menu - rotate, never all at once

- **Outcome first** - open at the end state, then rewind
- **Delayed reveal** - withhold the number the piece is built on until two-thirds through
- **Recontextualisation callback** - make an earlier detail mean something new
- **The oblique tangent** - one paragraph that parallels the theme without serving it, not tied back
- **The open thread** - name a question you cannot answer yet and leave it standing
- **Genuine ambivalence** - end with both feelings intact rather than a resolved lesson
- **The named thing** - swap every vague allusion for a real, checkable specific
- **Plain emotion** - replace body-performance with the stated feeling
- **Acknowledged reader** - one moment that admits someone is reading
- **End hot** - stop at the spike instead of the quiet coda
- **Lead with the complaint** - open a feature section with the real user problem that drove it, in their words

## Genre calibration

- **Blog posts** - full menu. One deliberate structural choice per post. No epilogue coda: when the piece lands, stop. Vary intensity across sections, since flat evenness is a tell
- **Newsletters** - point stated once, near the top or the bottom, not both. The PS is a natural oblique-tangent slot. Skip nonlinearity, since email scanning punishes it
- **Launch and release posts** - the shape is conventional and readers expect it, so the achievable wins are audits 1, 4 and 6. Cut the restated thesis, name real specifics, and make sure two posts shipping in the same week do not share one skeleton
- **Social posts** - state the insight at most once and let some posts not state it at all. Rotate skeletons. Never the same shape twice in a row. One light fourth-wall touch at most

## Claude fingerprint

Most drafts here come from Claude, whose fingerprint is the most distinctive of the five models:

- **The epilogue habit** - a wrap-up coda after the natural ending. Cut it and end earlier
- **Flat event escalation** - uniform intensity throughout. Vary stakes and energy across the piece
- **Reverent quiet endings** - occasionally end on the spike or unresolved instead

GPT drafts over-index on distant retrospective framing. Gemini produces the tidiest endings, so kill the bow on top.

## Scanner

```bash
python3 humanizer-stack/skills/structural-humanizer/scripts/structural_scan.py draft.md
```

Catches embodied-emotion cliches, takeaway markers, vague allusions and uniformity metrics. The judgment audits - theme explicitness, tidiness, shape convergence - it cannot see.

## Order and precedence

Run after `humanizer`. The voice layer runs last and wins on conflict: `brand-kit/voice.md` (or a `voice-match-writer` profile), and `aeo-launch-blog` for owned long-form. Where AEO asks for answer-first self-contained sections and this skill asks for delayed reveals or open threads, **AEO wins on the extractable claims** and this skill applies to everything around them.

## Honest limits

StoryScope studied roughly 5,000-word fiction, so applying it to short nonfiction is an inference rather than an established result. Nothing here makes text undetectable, and that is not the goal. The goal is writing that reads as though a person with a specific point of view wrote it.

## Attribution

Distilled from [humanizer-stack](https://github.com/NulightJens/humanizer-stack) by NulightJens (MIT), grounded in Russell et al. 2026 ([StoryScope](https://github.com/jenna-russell/storyscope)).