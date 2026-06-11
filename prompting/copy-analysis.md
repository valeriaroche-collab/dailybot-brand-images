# Prompting — Copy Analysis

How to read a brief and extract the message and copy **before** designing. Do
this first (step 1 of the SKILL workflow). A clear message drives a clear layout.

## Goal

Turn a vague request ("make a post about our new Linear integration") into a
structured copy brief you can hand to layout and image generation.

## Inputs to gather

If the brief is missing any of these, infer a sensible default and **flag the
assumption** to the user — don't stall.

- **Topic / what's happening** — the news, feature, story, or event.
- **Audience** — engineers, managers, founders, prospects, candidates.
- **Goal / desired action** — awareness, sign-up, apply, register, read.
- **Platform(s)** — drives size & tone (see `layouts/*`).
- **Post type** — picks the recipe (see `post-types/*`).
- **Proof / specifics** — names, metrics, integration partner, quote, date.
- **Mandatory elements** — logo, partner logo, CTA text, URL, legal.

## Extract the copy fields

Distill the brief into these fields. Keep every field short — social images are
not paragraphs.

| Field | Rule | Example |
|-------|------|---------|
| **Eyebrow / category** | 1–3 words, UPPERCASE label | `NEW INTEGRATION` |
| **Headline** | The single message. ≤ 8–12 words. Concrete, active. | `Sync Linear issues into every standup` |
| **Subhead** (optional) | One supporting line, ≤ 14 words | `Blockers and updates, surfaced automatically.` |
| **Body** (optional) | Only if the layout has room; ≤ 2 short lines | — |
| **CTA** | One action, 2–4 words | `Connect Linear` |
| **Meta** | Date, handle, partner, role, etc. | `Available today` |

## Message-first rules

- **One message per image.** If the brief has two ideas, pick the primary; move
  the rest to caption or a carousel slide.
- **Lead with the value, not the mechanism.** "See blockers before standup" beats
  "We added a webhook for Linear."
- **Be concrete.** Prefer specifics (names, numbers, outcomes) over adjectives.
  Avoid "powerful", "seamless", "revolutionary" filler.
- **Match Dailybot's voice:** clear, friendly, confident, low-hype. Plain words,
  short sentences. (See the product copy in `examples/Good_Examples/`.)
- **Mind length per platform:** X/IG headlines are shortest; LinkedIn/blog can
  carry one extra supporting line. The headline must read at thumbnail size.

## Decide what the visual must prove

From the copy, note what the image should **show** (drives `visual-concepts.md`):

- A feature → show the relevant **product UI motif** (report, check-in, chat).
- An integration → show **Dailybot + partner** connection (logos / a synced card).
- A customer story → show a **quote/kudos card** + a real human photo.
- Hiring → show **role + team/culture** cue.
- A concept → an **editorial line illustration** (à la "connect / improve").

## Output of this step

Produce a small copy brief like:

```
Platform:   LinkedIn (1200×1200)
Post type:  integration
Audience:   eng managers
Goal:       connect Linear (sign-up/activate)
Eyebrow:    NEW INTEGRATION
Headline:   Linear issues, right inside your standup
Subhead:    Blockers surface automatically — no extra tabs.
CTA:        Connect Linear
Meta:       Available today
Must show:  Dailybot report card with a synced Linear issue row
Mandatory:  Dailybot logo, Linear logo  [confirm partner-logo usage]
```

Hand this to `prompting/visual-concepts.md` (concept) and the relevant
`post-types/*` and `layouts/*` files.
