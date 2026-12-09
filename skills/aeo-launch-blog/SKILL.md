---
name: aeo-launch-blog
description: "Write the launch blog for a product or feature launch so it gets cited by ChatGPT, Claude, Perplexity and Google AI answers (AEO): answer-first sections, question-shaped headings, tables, FAQ from real demand, verified claims. Also covers partner case studies and the publishing checklist."
---

# AEO launch blog

Every launch gets a blog, written so an answer engine can lift any section and still get a correct answer that names the product. The answer is now assembled away from your site, so the copy has to be **extractable, quotable and attributable**. Written this way, a launch blog takes 5-10 minutes to draft and keeps earning citations long after the launch posts have scrolled away.

Read `brand-kit/voice.md` and `brand-kit/claims.md` first.

## Step 0 - ask once

1. **The topic and the product** - and where the cleared facts live
2. **The key message** - the one thing a model should repeat when asked about this product
3. **A reference post** - a blog to model structure and depth on. It wins on structure, depth, section order and pacing. Never copy its sentences, claims or numbers
4. **Demand data** - support and sales questions, tracked prompts in an AEO tool (for example Peec), Reddit and forum threads. Questions come from here, not from imagination

Precedence: the brand voice wins on voice and format, the reference wins on structure, this skill wins on extractability.

## Structure

- **Title** - the question, or the claim that answers it
- **Answer first** - the opening paragraph alone gives a model the complete, correct answer, with the product named in the same sentence as the claim
- **Visible date** - "Published [date]" at the top of the body, and absolute dates throughout ("In November 2026", never "last week")
- **One question per section** - question- or how-to-shaped H2s ("How to remove background noise from a video", "What the API returns"), each answer complete in its first two sentences
- **Facts as declaratives with the subject named** - "[Product] takes a full mix and returns one track per instrument", not "it's powerful"
- **Tables for specs and comparisons** - real HTML tables, never images. Keep comparison rows true by definition, so they make no unverifiable claim about a named competitor
- **State limits and caveats** - file caps, formats, what is editable, what is not supported. Models cite sources that state constraints
- **One "what's new" section** for a multi-feature launch, rather than one section per feature
- **Length** inside the range of the reference post

**Showing you are the best without saying it** - use several proof formats instead of a superlative: a category comparison table, a "previous version vs now" table, a benchmark chart in cleared wording, partner adoption figures, concrete specs (formats, limits, outputs).

## FAQ

- **From real demand** - tracked prompts and the sub-queries engines fan out to, then support and sales questions. Never invent a question nobody asks
- **Phrased the way people search** - "Can it fix a full-length video, or only short clips?"
- **Four or five questions**, each answer two or three sentences, true on its own, in the post's voice
- **No repeats** of what a table already says

## Language that gets picked up

- **Task and converter language people type** - "convert X to Y", "upload an MP3 or WAV", "one track per instrument"
- **Name input and output formats explicitly**
- **Specific over vague** - "frame-by-frame sound effects" beats "perfectly synchronized". Words like "perfectly" are vague claims; replace them with the mechanism
- **Light synonym variation** in the blog. Heavy synonym coverage belongs on agent-facing pages (FAQ pages, markdown versions, llms.txt)
- **Original data and first-hand numbers** are the most citable thing you can publish
- **Do not mass-produce permutations** - answer the core question well; engines decompose long questions themselves

## Partner case study (co-published)

1. **Intro** - two lines on the partner, what they built on your product and the headline adoption figure, two lines on your product, one line on your role
2. **What the partner is** - more detail in their language and punctuation
3. **What they built with your product** - what it does, how it works, usage proof, the user quote
4. **How their users use it** - their use cases, in their words, as bold-lead-in bullets
5. **Try it** - links to the partner, your docs and product page

Keep as much of the partner's own copy as possible, use the exact wording of their metric, and get approval on quotes, figures, wording changes, logos and the canonical URL.

## Claims

- Every claim traces to `claims.md`. If it goes further than the cleared line, flag it and offer the cleared version
- No accuracy percentages, benchmark numbers, dataset names, architecture, roadmap or pricing unless cleared
- No speed claims unless engineering confirmed them for this model
- No third-party tools used internally, no implementation details
- Only features in this release

## Publishing checklist (hand to whoever publishes)

- Server-rendered article body (some AI crawlers do not run JavaScript)
- One H1, the drafted H2/H3 structure, visible published and updated dates, author byline
- JSON-LD: `BlogPosting` or `TechArticle`, plus `FAQPage` for the FAQ
- Real HTML tables, alt text on every image, product page and posts linking to each other
- Stable slug, sitemap with lastmod, robots.txt not blocking AI crawlers, llms.txt, canonical agreed with partners

## Measure

- **Agent discovery** - which AI crawlers hit the page
- **Prompt visibility** - presence in answers to the tracked questions, read monthly like NPS, alongside competitors. Adding prompts changes coverage, not performance
- **Downstream** - referral traffic from LLM surfaces and "how did you hear about us" answers

## Deliver

Run `humanizer` then `structural-humanizer` (AEO wins on the extractable claims; the structural pass applies around them). Deliver plain markdown, plus draft notes: what changed, what needs partner or engineering approval, open questions.
