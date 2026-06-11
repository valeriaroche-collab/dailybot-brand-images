# Prompting — Visual Concepts

How to turn a copy brief (from `copy-analysis.md`) into a concrete visual concept
**before** writing a generation prompt. This is step 5 of the SKILL workflow.

## Goal

Decide *what the image shows and how it's laid out* — in words — so the
generation prompt (`image-generation.md`) has a clear target. Never jump
straight to a prompt without a concept.

## The Dailybot visual vocabulary

Pick the concept from one of these proven directions (all seen in
`examples/Good_Examples/`):

1. **Product-UI mockup** — a realistic, clean Dailybot interface element on a
   white surface: a check-in card, a stand-up report, a chat bubble ("Dailybot
   APP …"), a kudos card, or an agent-activity row. *Most credible, most used.*
   (Ref: `examples/Good_Examples/imagen2.jpeg`, `imagen3.png`.)
2. **Editorial minimal** — big lowercase Silka words + a light line illustration
   or a subtle gray motif (radar rings, a drawn hand, tiny bot faces), tons of
   whitespace, monochrome. *Best for concept/brand posts.*
   (Ref: `examples/Good_Examples/imagen1.jpeg`.)
3. **Character accent** — a clean white surface with the Dailybot mascot
   (`assets/main_character.png`) as a friendly accent beside copy or a card.
   *Best for culture, kudos, hiring, celebrations.*

Default to **#1 (product-UI)** unless the brief is conceptual or culture-driven.

## Build the concept (checklist)

For the chosen direction, specify in words:

- **Layout skeleton** — stacked / two-column / hero card (see
  `editor/canvas-structure.md` and the `layouts/*` templates).
- **Focal element** — the one thing that leads (headline or product card).
- **Supporting visual** — which exact motif (e.g. "a stand-up report card with
  3 check-in rows and a green AUTO-FILLED pill").
- **Brand elements** — logo placement, optional mascot, accent usage.
- **Palette** — white/off-white bg, `#171C21` text, **one** restrained accent
  (orange `#F26522` glow/pill or a single colored chip). Mostly monochrome.
- **Mood** — calm, premium, friendly, product-launch.

## Worked example

Brief: integration post, LinkedIn 1200×1200, "Linear issues right inside your
standup."

Concept:
```
Direction:  Product-UI mockup (#1)
Layout:     two-column — copy left, product card right
Focal:      headline "Linear issues, right inside your standup"
Visual:     a white Dailybot stand-up report card; one row shows a synced
            Linear issue (issue title + status chip); soft shadow, rounded 16px
Brand:      Dailybot logo top-left; Linear logo small on the synced row
Palette:    white bg, #171C21 text, one orange accent on the CTA pill
Mood:       credible, calm, product-led
CTA:        "Connect Linear" pill, orange
```
This concept maps cleanly to a generation prompt.

## Anti-concepts (reject these)

If your concept resembles any of these, scrap it (see `examples/Bad_Examples/`):

- ❌ A glowing neon 3D robot on a dark gradient with floating cubes.
- ❌ An isometric "person at a desk looking at a dashboard" stock illustration.
- ❌ A single object floating on a dark/empty void.
- ❌ Centered text on a blank canvas with no layout.
- ❌ A rainbow of decorative colors with no clear focal point.

## Output of this step

A short written concept (like the worked example). Hand it to
`prompting/image-generation.md` to produce the actual prompt, and cross-check it
against `editor/editor-rules.md` before generating.
