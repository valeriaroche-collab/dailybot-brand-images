# Editor — Canvas Structure

Canvas sizes, safe zones, margins, and the anatomy of a Dailybot post. Lock the
canvas **before** composing. Detailed per-platform variants live in `layouts/*`;
this file is the shared reference for dimensions and structure.

## Canvas sizes (px)

Always design at the native size below (or 2× for crisp export — see
`export-rules.md`). Use exact pixel dimensions; never eyeball aspect ratios.

| Platform / use | Dimensions (px) | Ratio | File |
|----------------|-----------------|-------|------|
| Instagram feed (square) | 1080 × 1080 | 1:1 | `layouts/instagram.md` |
| Instagram feed (portrait) | 1080 × 1350 | 4:5 | `layouts/instagram.md` |
| Instagram story / reel cover | 1080 × 1920 | 9:16 | `layouts/instagram.md` |
| LinkedIn single image | 1200 × 1200 | 1:1 | `layouts/linkedin.md` |
| LinkedIn portrait | 1080 × 1350 | 4:5 | `layouts/linkedin.md` |
| LinkedIn carousel (PDF page) | 1080 × 1080 | 1:1 | `layouts/linkedin.md` |
| LinkedIn link share image | 1200 × 627 | ~1.91:1 | `layouts/linkedin.md` |
| X / Twitter in-stream | 1600 × 900 | 16:9 | `layouts/twitter.md` |
| X / Twitter header | 1500 × 500 | 3:1 | `layouts/twitter.md` |
| Blog hero / header | 1600 × 900 | 16:9 | `layouts/blog.md` |
| Blog inline | 1200 × 675 | 16:9 | `layouts/blog.md` |
| Open Graph / social share | 1200 × 630 | ~1.91:1 | `layouts/blog.md` |

> Confirm any platform-specific spec against the platform's current guidelines;
> sizes above are standard recommended values. **[DEFINIR]** any non-listed
> format the brand needs (e.g. ads, email headers).

## Margins & safe zones

Define three nested regions on every canvas:

1. **Bleed / edge** — outermost ring. Keep nothing essential here.
2. **Margin** — the breathing room inside the edge. No text or logo touches the
   edge; everything important stays inside the margin.
3. **Safe zone** — the inner area guaranteed to be visible (not cropped by
   platform UI, avatars, buttons, or thumbnails).

### Default margins (scale with canvas)

| Canvas width | Outer margin | Notes |
|--------------|--------------|-------|
| 1080 px | 64–80 px | Square/portrait posts |
| 1200 px | 72–88 px | LinkedIn |
| 1600 px | 96–120 px | Wide (16:9, blog, X in-stream) |

Rule of thumb: outer margin ≈ **6–7%** of the shorter side. Keep it consistent
on all four sides unless a layout intentionally goes edge-to-edge with a
background panel.

### Platform UI safe zones (critical)

- **Instagram story (1080×1920):** keep text/logo/CTA within the center
  vertical band — avoid the **top ~250 px** and **bottom ~250 px** (profile,
  caption, and tap UI overlap there).
- **Instagram feed:** profile and caption sit outside the image, but the grid
  thumbnail is a center crop — keep the focal point centered enough to read as a
  thumbnail.
- **X header (1500×500):** the avatar overlaps the **bottom-left**; keep that
  corner clear. Right side gets cropped on some viewports — keep key content
  centered.
- **LinkedIn link image (1200×627):** the bottom may be overlaid by the link
  title/source card — avoid critical text in the bottom strip.

See each `layouts/*` file for exact per-platform safe-zone numbers.

## Anatomy of a post

Most Dailybot images are built from these slots. Not all are required, but each
present element snaps to the grid (see `brand/design-system.md`).

```
┌─────────────────────────────────────────────┐  ← margin
│  [LOGO]                          [eyebrow]    │  header zone
│                                               │
│  HEADLINE (display / H1)                      │  primary zone
│  Supporting subhead or body                   │
│                                               │
│  ┌───────────────────────────┐               │
│  │  PRODUCT MOTIF / VISUAL    │   [mascot]    │  content zone
│  │  (report card, chat, etc.) │               │
│  └───────────────────────────┘               │
│                                               │
│  [ PRIMARY CTA ]                 [meta/date]  │  footer zone
└─────────────────────────────────────────────┘  ← margin
```

- **Header zone:** logo (quiet, corner) + optional eyebrow/category label.
- **Primary zone:** the headline — the single largest, boldest element — plus a
  short subhead/body. Left-aligned by default.
- **Content zone:** the supporting visual (a product motif card, image, or
  illustration). This is where layouts differ most across post types.
- **Footer zone:** CTA, date/handle, or event details. One primary CTA only.

## Grid

- Use a **12-column** grid with consistent gutters (≈ 24–32 px on 1080).
- Common skeletons:
  - **Stacked:** eyebrow → headline → body → CTA → motif (good for square/story).
  - **Two-column:** copy left / visual card right (good for wide & portrait).
  - **Hero card:** one elevated card centered in negative space (good for quotes).
- Vertical rhythm: align baselines and keep consistent gaps from the spacing
  scale. Nothing floats off-grid.

## Pre-composition checklist

1. Pick the exact canvas size from the table above.
2. Draw margin + safe zone for the target platform.
3. Choose a grid skeleton that fits the post type.
4. Place logo and eyebrow in the header zone.
5. Reserve the primary zone for one headline.
6. Decide the content-zone motif/visual.
7. Confirm nothing essential sits in a platform safe zone.
