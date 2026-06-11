# Layout — X / Twitter

Specs and composition templates for Dailybot X/Twitter images. The feed is fast
and mostly mobile — design for a **single, punchy, legible** read. Shared sizing
in `editor/canvas-structure.md`; brand look in `brand/*`.

## Sizes (px)

| Variant | Dimensions | Ratio | Use |
|---------|------------|-------|-----|
| In-stream (landscape) | 1600 × 900 | 16:9 | Default in-feed image |
| In-stream (square) | 1080 × 1080 | 1:1 | Alternative, more height in feed |
| Header / profile banner | 1500 × 500 | 3:1 | Profile cover |
| Summary card (link) | 1200 × 628 | ~1.91:1 | Twitter card when sharing a URL **[DEFINIR]** confirm if used |

Default in-stream to **1600 × 900**. Note X crops landscape previews toward
**16:9**, so design to that ratio.

## Safe zones

- **In-stream (16:9):** outer margin **96–120 px**. Assume the preview may
  center-crop — keep the headline and focal element near the center band.
- **Header (1500 × 500):** the **avatar overlaps bottom-left** (~200×200 px
  circle) — keep that corner clear. Profile name/bio can overlay the lower-left;
  responsive crops trim left/right, so center the key message.

## Element placement

- **Logo:** top-left/right corner, quiet; `logo-black.png` on light.
- **Copy:** left-aligned, short and bold. The tweet text carries detail — the
  image should land **one** idea/headline. Keep it ≤ 8–10 words.
- **Product motif:** a single clean card (chat bubble, check-in, kudos) works
  well; keep it large and uncluttered for mobile.
- **Mascot:** optional accent; great for lighter/announcement tweets.
- **CTA:** usually lives in the tweet copy — keep the image clean; a small CTA
  pill is optional, not required.

## Composition templates

### A. Wide statement (16:9) — default
```
[logo]                                          [eyebrow]
HEADLINE (Silka Bold, 1–2 lines, big)
short supporting line
                                   [ product motif card / mascot ]
```
Headline left, one supporting visual right. Best for: announcements, launches.

### B. Product-UI wide
```
[logo]
HEADLINE
┌───────────────────────────────────────────────┐
│   realistic Dailybot report / chat mockup        │
└───────────────────────────────────────────────┘
```
Best for: showing the product, threads' lead image.

### C. Header banner (1500 × 500)
```
            HEADLINE / tagline (centered or right of avatar zone)
[avatar zone — keep clear]                      [logo + small motif]
```
One line of brand messaging; keep bottom-left clear for the avatar.

## Do / Don't (X/Twitter)

- ✅ One bold idea, big legible type, light bg, monochrome + restrained accent.
- ✅ Design to the 16:9 crop; keep focal content centered enough to survive it.
- ✅ Clean single product motif; readable on small mobile screens.
- ❌ No dense multi-point layouts (use the tweet/thread text instead).
- ❌ No dark/neon/3D-robot or isometric stock scenes (`examples/Bad_Examples/`).
- ❌ No content in the header avatar overlap zone.
