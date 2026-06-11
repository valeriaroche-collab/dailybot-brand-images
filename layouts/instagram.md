# Layout — Instagram

Specs and composition templates for Dailybot Instagram images. Shared sizing
rules live in `editor/canvas-structure.md`; brand look lives in `brand/*`.

## Sizes (px)

| Variant | Dimensions | Ratio | Use |
|---------|------------|-------|-----|
| Feed square | 1080 × 1080 | 1:1 | Default feed post |
| Feed portrait | 1080 × 1350 | 4:5 | Max vertical real estate in feed |
| Story / Reel cover | 1080 × 1920 | 9:16 | Full-screen vertical |
| Carousel page | 1080 × 1080 (or 1080×1350) | 1:1 / 4:5 | Multi-slide; keep all pages same size |

Prefer **4:5 portrait** for feed (largest footprint). Export at native or 2×
(see `editor/export-rules.md`).

## Safe zones

- **Feed (1:1 / 4:5):** outer margin **64–80 px** all sides. Keep the focal
  point readable as a small grid thumbnail.
- **Story (9:16):** keep all text/logo/CTA inside the center band — avoid the
  **top ~250 px** (profile/close UI) and **bottom ~250–320 px** (caption, reply
  bar, swipe-up/link sticker).
- **Carousel:** keep consistent margins across every page; don't let key content
  fall in the 60 px gutters where slides meet on swipe.

## Element placement

- **Logo:** top-left or top-right corner, small and quiet. Use `logo-black.png`
  on light backgrounds, `logo-white.png` on dark panels. Keep ~64 px clear space.
- **Copy:** left-aligned. Eyebrow (UPPERCASE label) → headline (Silka Bold) →
  short subhead. Headline is the single focal element.
- **Mascot:** optional accent (10–25%), peeking from a bottom corner or beside a
  card. Use `assets/main_character.png`. Keep out of text/logo safe zones. Skip
  on serious/data posts.
- **CTA / meta:** bottom zone. One CTA pill or a short "@dailybot.com" handle.

## Composition templates

### A. Stacked (default feed)
```
[logo]                         [eyebrow]
HEADLINE (Silka Bold, 2–3 lines)
short supporting subhead
┌───────────────────────────┐
│ product motif card        │     [mascot peek]
│ (check-in / report / kudos)│
└───────────────────────────┘
[ CTA pill ]                   [handle]
```
Best for: announcements, feature launches, single-message posts.

### B. Editorial minimal (à la "connect / improve")
```
        word            [small line illustration]            word
                 lots of whitespace, monochrome
```
Big lowercase Silka words, a light gray motif (radar / line drawing / tiny bot
faces) centered. Black on white, generous negative space. Best for: brand /
concept posts.

### C. Product-UI hero
```
[logo]
HEADLINE
┌─────────────────────────────────────┐
│  realistic Dailybot UI mockup         │
│  (chat bubble, check-in card, kudos)  │
└─────────────────────────────────────┘
```
A single elevated white card showing real product chrome. Best for: showing the
product, customer stories, kudos.

## Story specifics

- Vertical flow: top third = headline, middle = visual/card, bottom third (above
  the safe zone) = CTA. Stack, don't center everything.
- If using a swipe-up/link sticker, leave the bottom clear for it.

## Carousel specifics

- **Slide 1 = hook** (headline + eyebrow + logo). **Middle slides** = one idea
  each (a stat, a step, a feature) on consistent layout. **Last slide = CTA**.
- Keep type scale, margins, and accent identical across slides for cohesion.
- Number exported files `_p01`, `_p02`, … (see `editor/export-rules.md`).

## Do / Don't (Instagram)

- ✅ Light bg, monochrome + restrained accent, one focal headline.
- ✅ Real product motifs and clean cards; readable at thumbnail size.
- ❌ No dark/neon backgrounds, generic 3D robots, or isometric stock scenes
  (see `examples/Bad_Examples/`).
- ❌ No text inside story safe zones; no edge-touching logos.
