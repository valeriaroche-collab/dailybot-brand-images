# Dailybot — Design System

Reusable building blocks for composing Dailybot images. Use these so every image
feels like it came from the same product. Pair with `color-palette.md` and
`typography.md`.

## Surfaces & backgrounds

- **Base canvas:** `#FFFFFF` or `#FAFAFA`.
- **Subtle gradient (optional):** very soft top-to-bottom or radial wash, e.g.
  `#FFFFFF → #FAFAFA`, or a faint warm tint near an orange accent
  (`#FFFFFF → #FFF4E5`, low opacity). Keep gradients barely perceptible.
- **Section panels:** `#F3F4F6` blocks with `#E5E7EB` borders to separate zones.
- **Dark panel (optional, not default):** `#171C21` surface for contrast moments.

## Cards

Cards are the primary structural element (they mirror Dailybot's report/check-in
UI). Use them to hold mock product content, stats, quotes, or feature callouts.

- **Background:** `#FFFFFF`.
- **Border:** 1px `#E5E7EB` (or borderless if relying on shadow).
- **Corner radius:** 16–24 px on a 1080 px canvas (large, friendly). Small
  chips/pills: 9999 px (fully rounded). Buttons: 10–14 px.
- **Padding:** generous — 24–40 px interior padding.
- **Stacking:** allow slight overlap or a gentle tilt (±2–4°) for depth on hero
  compositions; keep primary content cards straight and readable.

## Shadows (soft, never harsh)

- **Resting card:** `0 1px 2px rgba(23,28,33,0.06)` + `0 8px 24px rgba(23,28,33,0.08)`.
- **Elevated/hero card:** `0 12px 40px rgba(23,28,33,0.12)`.
- **Rule:** shadows are soft, low-opacity, neutral (based on `#171C21`). No
  black hard shadows, no colored glows, no neon.

## Radii scale

| Element | Radius |
|---------|--------|
| Large cards / panels | 20–24 px |
| Standard cards | 16 px |
| Buttons | 10–14 px |
| Pills / tags / avatars chips | fully rounded (9999) |
| Inline images inside cards | 12 px |

## Spacing scale

Use a consistent 4/8 px-based rhythm (scaled to canvas). On a 1080 px canvas:

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`

- Outer margins: see `editor/canvas-structure.md` per platform.
- Gap between stacked blocks: 24–32 px.
- Gap between a label (eyebrow) and its headline: 8–12 px.

## Buttons & CTAs

- **Primary CTA:** solid `#F26522` fill, white text (Silka SemiBold), radius
  10–14 px, comfortable padding (12–16 px vertical / 20–28 px horizontal).
- **Secondary CTA:** white fill, `#E5E7EB` border, `#171C21` text.
- **Pill / tag:** fully rounded, `#FFF4E5` fill with `#F26522` text, or
  `#F3F4F6` fill with `#374151` text.
- Only **one primary CTA** per image.

## Gradients & accents

- Keep gradients subtle and neutral; orange gradients only on small accent
  elements (a CTA, a highlight bar), never as a full background.
- Accent bar / underline: a short `#F26522` rule under or beside the headline is
  an on-brand way to add a focal accent.

## Logo (single source of truth)

The Dailybot logo in images is **always** the official asset — never a
generator-invented mark and **never the blue robot avatar** that appears in some
product screenshots.

**Logo shape (memorize it):** a solid dark (`#171C21`) **circle** containing
**two white vertical pill / oval eyes**, plus a **small separate dark dot
floating at the upper-left** of the circle. It is a circle, not a squircle, and
the detached top-left dot is essential — don't omit it.

- **Light backgrounds → `assets/logo-black.png`**.
- **Dark backgrounds → `assets/logo-white.png`**.
- **Never let the generator draw the mark.** It gets the shape wrong (square,
  missing dot, wrong eyes) or invents a blue robot. Always leave the spot
  **empty** and composite the real PNG with `editor/composite-logo.py`.
- This applies **everywhere the mark appears**, including the small **app avatar
  inside chat/check-in/kudos motifs** ("Dailybot · APP"). Leave that avatar slot
  empty in generation, then drop the real mark in with
  `--x-pct/--y-pct` (see `prompting/editing-rules.md`). Never a blue/colored robot.
- Never recolor, stretch, skew, or add effects to the logo.

## Iconography

- Style: **line icons**, ~2 px stroke, rounded caps/joins, consistent weight.
  Simple and modern (Lucide/Feather-style).
- Color: `#374151` default; `#F26522` when an icon is the accent.
- Sit icons inside rounded chips (`#F3F4F6`) for product-UI motifs.
- **[DEFINIR]** Confirm whether Dailybot ships an official icon set; if so,
  prefer it over generic line icons.

## Product motifs (use to feel on-brand)

Real Dailybot UI elements are encouraged as visual content:

- **Check-in rows:** avatar + name + short update text, stacked in a card.
- **Report cards:** "Daily Stand-up report" header + bullet list + small footer.
- **Chat bubbles:** app message bubble (e.g. "Dailybot · APP") with rounded
  corners. The app avatar is the **black/white logo mark** (`logo-black.png` /
  `logo-white.png`) — never a blue/colored robot.
- **Agent activity:** a row with an agent name + status line (e.g. "Deploy
  agent · Run completed 8:45 AM").
- **Kudos:** a recognition card with an avatar, value tags, and a short quote.
- **Insight callout:** a small highlighted note ("Smart insight: …").

## Grid

- Default to a **12-column** mental grid with consistent gutters.
- Common layouts: single hero card centered in negative space; two-column
  (copy left / visual right); stacked (eyebrow → headline → body → CTA → asset).
- Align everything to the grid; nothing floats arbitrarily.

## Reusable component checklist

When building, assemble from: `background → optional panel → card(s) → headline
block (eyebrow + title + body) → CTA → product motif → logo → mascot (optional)`.
Not every element is required, but each should snap to the grid and follow the
radii/shadow/color rules above.
