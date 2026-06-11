# Layout — Blog

Specs and composition templates for Dailybot blog images: hero/header images,
inline figures, and Open Graph share images. Blog visuals lean editorial and
calm — they support reading, not shout. Shared sizing in
`editor/canvas-structure.md`; brand look in `brand/*`.

## Sizes (px)

| Variant | Dimensions | Ratio | Use |
|---------|------------|-------|-----|
| Hero / header | 1600 × 900 | 16:9 | Top-of-article image |
| Hero (wide) | 1920 × 1080 | 16:9 | Large-screen hero **[DEFINIR]** confirm CMS max width |
| Inline figure | 1200 × 675 | 16:9 | In-article illustration |
| Inline (square) | 1080 × 1080 | 1:1 | Smaller inline asset |
| Open Graph / share | 1200 × 630 | ~1.91:1 | Social preview when the post is shared |

Default hero to **1600 × 900**. Always also produce a **1200 × 630 OG** image so
shares look intentional (see `editor/export-rules.md`).

## Safe zones

- **Hero (16:9):** outer margin **96–120 px**. The CMS may overlay the article
  title/author on the hero — if so, keep the focal element off-center (e.g.
  right side) and leave a calm area for the text overlay. **[DEFINIR]** confirm
  whether the blog overlays text on the hero.
- **OG (1200 × 630):** keep key content centered and away from edges; some
  platforms crop slightly and overlay the domain/title at the bottom.

## Element placement

- **Logo:** small, quiet corner — or omit on inline figures where it would
  distract. Heroes should carry light branding.
- **Copy:** minimal. A hero may show the **article title** or a short concept
  phrase, left-aligned, Silka Bold. Inline figures usually need **no headline**.
- **Visual:** editorial and conceptual — a clean line illustration, a light
  diagram, or a real product motif. Favor the minimal monochrome style of
  `examples/Good_Examples/imagen1` (concept) and `imagen3` (product UI).
- **Mascot:** sparing; fine for lighter topics, avoid on serious/technical pieces.

## Composition templates

### A. Concept hero (editorial minimal)
```
        CONCEPT PHRASE / title (left)        [light line illustration or
                                              subtle gray motif, right]
                  generous whitespace, monochrome
```
Best for: opinion/thought-leadership, "how teams work" pieces.

### B. Product hero
```
[logo]                                              [eyebrow / category]
TITLE
┌──────────────────────────────────────────────────┐
│  realistic Dailybot report / check-in / chat card   │
└──────────────────────────────────────────────────┘
```
Best for: product, feature, and how-to articles.

### C. Inline figure (no headline)
```
┌──────────────────────────────────────────┐
│  one clean diagram / UI card / illustration │
└──────────────────────────────────────────┘
            optional small caption below
```
Best for: explaining a step, flow, or feature within the article body.

### D. Open Graph (1200 × 630)
```
[logo]                                      [category]
ARTICLE TITLE (Silka Bold, 1–2 lines)
short supporting line / dailybot.com
```
Make the title the focal point; it must read at small preview sizes.

## Do / Don't (Blog)

- ✅ Calm, editorial, light bg, monochrome + restrained accent.
- ✅ Concept line-art or real product motifs; lots of whitespace.
- ✅ Always ship a matching OG image for shares.
- ❌ No dark/neon/3D-robot or isometric stock scenes (`examples/Bad_Examples/`).
- ❌ No busy hero that fights the article title overlay.
- ❌ No tiny, unreadable text in the OG image.
