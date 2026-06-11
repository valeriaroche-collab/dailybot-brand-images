# Prompting — Image Generation

How to write a prompt for the image generator once you have a concept (from
`visual-concepts.md`). This is step 6 of the SKILL workflow. Always carry the
brand defaults into the prompt — the generator does not know them.

## Prompt structure

Write prompts in **English**, in this order. Be specific and concrete; vague
prompts drift off-brand.

```
[1 SUBJECT]      what the image shows (the concept's focal element + motif)
[2 LAYOUT]       composition skeleton, alignment, where each element sits
[3 STYLE]        Dailybot look: clean, light, premium SaaS, flat, modern
[4 PALETTE]      white/off-white bg, near-black #171C21 text, restrained accent
[5 TYPE]         Silka-like geometric sans; headline copy if rendering text
[6 BRAND]        logo placement, optional mascot, product-UI fidelity
[7 TECH]         aspect ratio / size, high detail, crisp edges
[8 NEGATIVE]     what to avoid (see negative list)
```

## Reusable brand style block (paste into every prompt)

```
Style: clean modern SaaS marketing graphic, product-launch aesthetic, flat
design with soft depth. Light background (white / #FAFAFA), near-black text
(#171C21), mostly monochrome with a single restrained accent. Soft low-opacity
shadows, rounded corners (16–24px), thin #E5E7EB borders, generous whitespace,
strong grid-based layout. Geometric sans-serif typography (Silka-like). Premium,
friendly, calm. Editorial, not busy.
```

## Negative prompt (always include)

```
Negative: dark background, navy/purple gradient, neon, glow, lens flare, cyberpunk,
sci-fi, generic 3D robot, glossy 3D mascot, glowing eyes, floating cubes,
isometric stock illustration, person at a desk cliché, clip art, stock photo
collage, busy/cluttered layout, centered text on empty background, rainbow colors,
heavy drop shadows, gradients as full background, watermark, distorted/garbled
text, any drawn or invented logo / wordmark / brand mark, stretched or recolored logo,
blue robot avatar, colored robot mascot as the app avatar.
```

> **App avatar inside motifs = the real logo mark.** When a chat/check-in/kudos
> card shows a "Dailybot · APP" avatar, **leave the avatar slot empty white** in
> the prompt and composite the real `logo-black.png` afterward
> (`composite-logo.py --x-pct --y-pct`). Never let the generator draw it and
> never a blue/colored robot. The real mark = a dark **circle** + two white
> vertical pill eyes + a small **detached dot at the upper-left**.

> **Never let the generator draw the logo.** Generators always invent a wrong
> mark. Instead, instruct the prompt to **leave a clear, empty corner** (e.g.
> "clean empty space in the top-right corner, no logo"), then composite the real
> asset afterward with `editor/composite-logo.py` (see `editing-rules.md`).

## Rendering text vs. adding it later

- Image generators often **garble text**. Prefer to generate the **scene/layout
  with placeholder or no text**, then add real headlines/CTAs in an editor for
  crisp Silka type (see `editor/export-rules.md`).
- If you must render text in-prompt, keep it to a **short headline**, specify
  "clean geometric sans-serif, perfectly legible, correctly spelled: '<text>'",
  and review for typos. Never trust long copy from the generator.

## Brand assets in prompts

- The generator won't reproduce the exact logo/mascot. Prompt it to leave a
  **clear empty corner / spot** (explicitly: "no logo in the corner"), then
  composite the real files afterward. For the logo, use the deterministic helper
  `editor/composite-logo.py` (see `editing-rules.md`). Asset files:
  - Logo: `assets/logo-black.png` (light bg) / `assets/logo-white.png` (dark).
  - Mascot: `assets/main_character.png` (B/W rubber-hose cartoon character) or
    the ninja variant `assets/logo_animado.png`.
  - Icon mark: `assets/logo-black.png` (dark circle + two white vertical pill
    eyes + a small detached dot at the upper-left).
- If the tool supports **reference images**, pass the relevant asset and the
  closest `examples/Good_Examples/*` as style references.
- Never let the generator invent a different robot/mascot — that produces the
  off-brand look in `examples/Bad_Examples/`.

## Example prompts

### A. Product-UI mockup (integration post)
```
Subject: a single clean Dailybot stand-up report card floating on a white
surface; the card shows a header row "Dailybot · APP" with an EMPTY white avatar
slot to the left of the name, three check-in rows with small round person
avatars and short update text, one row highlighted with a synced issue and a
small status chip; a green "AUTO-FILLED" pill; an outlined button labeled
"Send check-in" in the corner.
Layout: card right-of-center, large negative space upper-left for a headline,
EMPTY top-left corner reserved for the logo. Left-aligned.
Post-edit: composite the real logo into the corner and the empty app-avatar slot
(composite-logo.py); never let the generator draw the mark.
Style: <brand style block>.
Palette: white background, #171C21 text, mostly monochrome, one orange (#F26522)
accent as a soft glow on the button.
Tech: 1200x1200, high detail, crisp edges, sharp UI.
Negative: <negative prompt>.
```

### B. Editorial minimal (concept post)
```
Subject: a minimalist editorial brand graphic; two big lowercase words in bold
geometric sans, one on the far left and one on the far right; in the center, a
light gray concentric-circle "radar" motif with a few tiny friendly black bot
faces and small speech bubbles.
Layout: horizontal, lots of whitespace, perfectly balanced.
Style: <brand style block>, black and white, monochrome.
Tech: 1600x900, crisp vector-like edges.
Negative: <negative prompt>.
```

### C. Character accent (culture/kudos)
```
Subject: a clean white card showing a kudos message (avatar, name, short quote,
a small value tag), with the friendly Dailybot mascot peeking from the bottom
corner giving a thumbs-up.
Layout: card center-left, mascot bottom-right accent, headline top-left, logo
top-right.
Style: <brand style block>.
Palette: white bg, #171C21 text, one orange accent.
Tech: 1080x1080, high detail.
Negative: <negative prompt>.
```

## Before you generate

1. Concept exists and passed `editor/editor-rules.md` mental check.
2. Prompt includes subject, layout, brand style block, palette, tech, negatives.
3. Text is short/placeholdered (add real copy in edit step).
4. Asset compositing planned (don't rely on generated logo/mascot).
5. Correct aspect ratio for the platform (`layouts/*`).

After generating, go to `prompting/editing-rules.md` to refine, then
`editor/export-rules.md` to export.
