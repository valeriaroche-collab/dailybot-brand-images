# Editor — Export Rules

How to export and deliver a finished Dailybot image. Run the review pass in
`editor-rules.md` first; only export images that pass.

> **Composite the real logo before export.** A generated base must never carry a
> generated logo. Overlay the official asset with `editor/composite-logo.py`
> (see `prompting/editing-rules.md`) as the last edit step, then export.

## Format by use

| Use | Format | Why |
|-----|--------|-----|
| Social post with text/UI (most cases) | **PNG** | Crisp edges on text, cards, logos. Default. |
| Photographic / full-bleed imagery, no fine text | **JPG** (quality 85–90) | Smaller file for photo-heavy art. |
| Logos / flat vector art (when source is vector) | **SVG** | Scalable, sharp. Only if a true vector source exists. |
| LinkedIn carousel | **PDF** (multi-page, 1080×1080 pages) | LinkedIn's native carousel/document format. |
| Animated / motion post | **[DEFINIR]** (MP4 / GIF) | Confirm if motion is in scope. |

Default to **PNG** for branded social/marketing graphics with text.

## Resolution & DPI

- Design and export at the **native pixel size** from
  `editor/canvas-structure.md` (e.g. 1080×1080).
- For maximum crispness, design at **2×** and export at native, or export 2× and
  let the platform downscale. Keep the **aspect ratio exact** — never stretch.
- **DPI is irrelevant for screen delivery** (pixels are what matter). Only set
  DPI (300) if the asset will be **printed**; otherwise leave at 72 and rely on
  pixel dimensions.

## Quality & compression

- **PNG:** export 24-bit (PNG-24) for gradients/shadows; optimize losslessly
  (e.g. pngquant/oxipng) to reduce size without visible loss.
- **JPG:** quality 85–90. Avoid < 80 (banding on gradients, artifacts on text).
- **Target file size:** keep under platform limits with margin —
  aim **≤ 2 MB** for feed images, **≤ 5 MB** for large/wide images.
  **[DEFINIR]** confirm any brand/platform hard limits to enforce.
- Never re-save a JPG repeatedly (generational loss). Re-export from source.

## Color

- Export in **sRGB**. Convert/assign sRGB before export so colors match across
  platforms. Do not deliver in Display P3 or Adobe RGB for social.
- Verify brand colors survived export: accent reads as `#F26522`, text `#171C21`.

## File naming

Use lowercase **kebab-case**, no spaces, with a consistent structure:

```
dailybot_<post-type>_<platform>_<short-slug>_<size>[_v<n>].<ext>
```

Rules:
- `post-type`: `announcement` | `feature` | `integration` | `customer-story` |
  `hiring` | `webinar`.
- `platform`: `ig-feed` | `ig-portrait` | `ig-story` | `li-single` |
  `li-carousel` | `li-banner` | `x-stream` | `x-header` | `blog-hero` | `og`.
- `short-slug`: 2–4 words describing the topic (kebab-case).
- `size`: pixel dimensions, e.g. `1080x1080`.
- `v<n>`: optional version, starting at `v1`.
- Carousel pages: append `_p01`, `_p02`, … in order.

**Examples:**
```
dailybot_feature_li-single_smart-reports_1200x1200_v1.png
dailybot_integration_ig-feed_linear-sync_1080x1080.png
dailybot_announcement_x-stream_dailybot3-launch_1600x900.png
dailybot_hiring_li-carousel_backend-eng_1080x1080_p02.png
```

## Destination folder

- **[DEFINIR] Confirm the canonical output folder.** Until confirmed, save
  exports to an `exports/` (or `examples/good/.../outputs/`) location agreed with
  the brand owner — **do not** write into `assets/` (reserved for source brand
  assets) or overwrite reference files in `examples/`.
- Keep editable **source files** (layered design files) separate from flattened
  **export files**; deliver exports, retain sources.

## Pre-delivery checklist

1. Passed the `editor-rules.md` review pass.
2. Correct **format** for the use (PNG default).
3. **Exact** canvas dimensions and aspect ratio; no stretching.
4. **sRGB**; brand colors verified (`#F26522`, `#171C21`).
5. Optimized; under target file size and platform limits.
6. **File name** follows the convention above.
7. Saved to the agreed destination; sources retained.
8. For carousels: pages numbered and in order.
