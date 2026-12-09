---
name: launch-copy
description: "Write the launch post, the thread and the LinkedIn version for a product launch or feature announcement on X and LinkedIn, plus captions for the launch video and each use-case video. House voice from the brand kit, verified claims, both humanizer passes."
---

# Launch copy for X and LinkedIn

One launch usually needs: the main X post that carries the launch video, a thread of use-case posts under it (one video each), a LinkedIn post, and the comment block with links. This skill writes all of them so they read as one campaign. Blogs go to `aeo-launch-blog`; creator replies and quote posts go to `creator-amplification`.

## Step 0 - ask before drafting

Ask once, in one short message, for whatever is missing:

1. **Formats** - main post, thread, LinkedIn, video captions, or a subset
2. **The key hook** - the one thing the reader should get curious about or remember (a headline figure, a new capability, a partner's authority)
3. **Reference posts** - a post to model structure and depth on. It is the spec for shape and length, never for sentences or claims
4. **Source material** - release notes, launch page, brief, and `brand-kit/claims.md`

If nobody answers, state the assumptions at the top of the draft and carry on.

## Workflow

1. Read `brand-kit/voice.md`, `brand-kit/claims.md` and the reference posts
2. Gather the facts. Never draft from memory
3. Draft the main post first, then cut every other asset from it
4. `humanizer`, then `structural-humanizer`
5. Claims check against `claims.md`
6. Deliver plain markdown to copy and paste, with a short note on what changed and what still needs confirming

When the voice rules and the humanizer passes conflict, the voice rules win.

## Shared rules

- **Hooks run two lines** - a one-line declarative hook, then a second line that foreshadows the body and creates curiosity. Never a single standalone sentence
- **Lead with the strongest fact or the biggest name.** For a partnership, lead with the partner's authority, then say what the partner product is before what you can do in it
- **Every line flows into the next** - the post reads as one thought. Vary sentence length and join clauses instead of stacking staccato fragments
- **Links go in the comments** - the post ends with a pointer such as "Try it in the comments👇"
- **No update counts** - "new major updates", not "9 updates", so the post survives a scope change
- **Partners' features are theirs** - describe what a partner built in their words and tag them
- **Write for an outside reader** - no internal rationale, no sales framing, never the word "customer". Say "you", "users", "teams"
- **No AEO structure on social** unless asked

**Mechanics** (unless `voice.md` says otherwise)
- No em dashes; a spaced hyphen ( - ) or a comma instead
- No rhetorical questions; full declarative sentences
- No hashtags; one or two emoji at most, mostly the pointer at the end
- Product names exactly as branded, every time
- Cut hedging, filler adjectives and self-narrating lead-ins ("Here is the part...")

## Main X post

Format for product announcements: a two-line hook, a short lead-in, ">" bullets, then a closing benefit line.

```
[Hook line: the launch in one declarative sentence]
[Line 2: what it means for the reader, creating curiosity]

What's new:
> [Feature name first, a compact noun phrase]
> [Feature name first, a compact noun phrase]
> [Feature name alone, if self-explanatory]

[Closing benefit line]

Try it in the comments👇
```

**Bullets**
- Fit on one line each
- Compact noun phrases built on participles, not relative clauses: "Tempo map export following the recording's real timing", not "Tempo map export that follows..."
- Drop articles where possible, cut contrast clauses and trailing specifics, keep feature names capitalised at the front
- Understandable to the target user, not internal jargon

## The thread (use-case posts)

The thread is where a launch compounds. Each post carries one use-case video, and creators get the same videos to post as their own assets, so the launch shows up across many feeds pointing back to the main post.

- **One use case per post** - open on the outcome for that use case, one or two lines, then the video
- **Different opening every post** - no two posts in the thread share a first word or a skeleton
- **Same claims, no new ones** - every post traces to `claims.md`
- **Order** - strongest or most visual use case first, then by audience size

```
[Use case outcome in one line]
[One line on how, in the user's words]

[video]
```

## LinkedIn

- **Mirrors the X post** - the same hook, then "→" bullets that copy the X list exactly rather than expanding it
- **Extra length goes into context** - one or two lines on what the partner product is, the contrast with the old way, a user quote. Never into longer bullets
- **Paragraphs of at most two sentences**, around 12 words each. Announcement tone with a human touch
- **Fits on about one page** of a Google Doc. Cut redundancy and filler, not structure or narrative

## Video captions

- **Launch video** - the main post is the caption
- **Use-case videos** - the thread posts are the captions; for creators, `creator-amplification` writes captions in their own voices
- **Sound-on cue** - add "Sound on 🔊" when audio is the point

## Comment block

```
Comments:
Read the blog: [link]
Try it: [link]
```

## Final checklist

- [ ] Formats, key hook, reference posts and sources confirmed, or assumptions stated
- [ ] Every claim traces to `claims.md`, no-go list checked
- [ ] Two-line hooks built on the agreed key message
- [ ] Bullets one line each, LinkedIn mirrors X
- [ ] Thread posts each open differently
- [ ] No em dashes, no rhetorical questions, no banned phrases, names spelled as branded
- [ ] Both humanizer passes done
- [ ] Plain markdown, with a note on what changed and what to confirm
