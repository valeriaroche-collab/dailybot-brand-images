# Layout — LinkedIn

Specs and composition templates for Dailybot LinkedIn images. LinkedIn is the
primary B2B channel — lean professional, product-led, and clean. Shared sizing
in `editor/canvas-structure.md`; brand look in `brand/*`.

## Sizes (px)

| Variant | Dimensions | Ratio | Use |
|---------|------------|-------|-----|
| Single image (square) | 1200 × 1200 | 1:1 | Default feed post |
| Single image (portrait) | 1080 × 1350 | 4:5 | More vertical space in feed |
| Carousel / document page | 1080 × 1080 | 1:1 | Multi-page PDF document |
| Link share (OG) image | 1200 × 627 | ~1.91:1 | Auto-pulled when sharing a URL |
| Banner (personal/company cover) | 1128 × 191 (personal) / 1128 × 376 (company page) | — | Profile/page cover **[DEFINIR]** confirm which banner is needed |

Default to **1200 × 1200** for feed posts; **PDF carousel** for step/feature
breakdowns; **1200 × 627** when the post is primarily a link.

## Safe zones

- **Feed (1:1 / 4:5):** outer margin **72–88 px**. Content reads in-feed and as a
  notification thumbnail.
- **Link image (1200 × 627):** the bottom strip may be overlaid by the link
  title/source card — keep critical text out of the **bottom ~120 px**.
- **Carousel PDF:** uniform margins on every page; LinkedIn shows page edges, so
  don't bleed key content to the very edge.
- **Banner:** profile photo and text overlay the **left/bottom** — keep that
  area clear; center the key message.

## Element placement

- **Logo:** top-left/right corner, quiet. `logo-black.png` on light surfaces.
- **Copy:** left-aligned, professional tone. Eyebrow → headline → one supporting
  line. Headlines can be slightly longer than IG but still ≤ 12 words.
- **Product motif:** LinkedIn rewards credible product proof — show a real
  Dailybot report/check-in/kudos card (see `examples/Good_Examples/`).
- **Mascot:** sparing. OK for hiring, culture, celebration posts; avoid on
  enterprise/security/data posts.
- **CTA / meta:** one CTA or a clear value line; company handle optional.

## Composition templates

### A. Two-column (copy + product card) — default
```
[logo]                                  [eyebrow]
HEADLINE (Silka Bold)        |   ┌──────────────────┐
supporting subhead            |   │ Dailybot UI card  │
[ CTA pill ]                  |   │ (report / kudos)  │
                              |   └──────────────────┘
```
Best for: feature launches, integrations, announcements.

### B. Single product-UI hero
```
[logo]                                   [eyebrow]
HEADLINE
┌──────────────────────────────────────────┐
│   realistic Dailybot report / chat mockup  │
└──────────────────────────────────────────┘
[ CTA ]                                   [handle]
```
Best for: "show the product" posts, customer stories.

### C. Carousel (PDF document)
- **Slide 1:** hook headline + logo (cover).
- **Slides 2–n:** one idea per slide — a step, stat, feature, or quote — on a
  consistent layout.
- **Final slide:** CTA + logo.
- Keep type scale, margins, accent identical across pages.

## Link-share (1200 × 627) specifics

- Treat as a wide banner: headline left, product motif right, logo corner.
- Big, legible headline (it renders small in-feed). Keep bottom 120 px clear.

## Do / Don't (LinkedIn)

- ✅ Professional, credible, product-led; light bg, monochrome + restrained accent.
- ✅ Real Dailybot UI mockups as proof; readable headline at small sizes.
- ✅ Carousels for "how it works" / multi-point stories.
- ❌ No dark/neon/3D-robot or isometric stock scenes (`examples/Bad_Examples/`).
- ❌ No critical text in the link-card bottom strip or banner overlap zones.
