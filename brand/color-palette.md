# Dailybot — Color Palette

Use these exact values. Do not invent or approximate brand colors. Values marked
**[confirmed]** were extracted from the live Dailybot site; values marked
**[DEFINIR]** must be confirmed by the brand owner before relying on them.

## Color philosophy: monochrome-first

Dailybot images are **monochrome-first**: black, white, and gray do the heavy
lifting. This is confirmed by the brand references in `examples/Good_Examples/`,
which are almost entirely black/white/gray with only a tiny touch of color (a
single pill, a soft glow, one app avatar).

- **Default scheme is black + white + gray**, not "white with orange."
- **Orange `#F26522` is a sparing accent**, not a primary surface — often a
  single CTA, a soft glow, or one highlighted chip. An image can be fully
  on-brand with **no orange at all**.
- Treat any other hue as **illustrative only** (inside a faithful product-UI
  motif), never as a design color.

If in doubt, remove color. A clean monochrome composition beats a colorful one.

## Primary roles

| Role | HEX | Notes |
|------|-----|-------|
| Primary text / dark | `#171C21` **[confirmed]** | Near-black charcoal. Headlines and body text on light bg. The dominant ink. |
| Background (light) | `#FFFFFF` **[confirmed]** | Default canvas background. |
| Background (off-white) | `#FAFAFA` **[confirmed]** | Subtle surface / section separation. |
| Accent (orange) — **sparing** | `#F26522` **[confirmed]** | Logo mark + single restrained accent. One CTA / glow / highlight only. Optional. |

## Neutral scale (UI grays)

Extracted from the site; use for cards, borders, secondary text, dividers.

| Token | HEX | Typical use |
|-------|-----|-------------|
| gray-50 | `#FAFAFA` | Page / card surface |
| gray-100 | `#F3F4F6` | Card background, subtle fills |
| gray-200 | `#E5E7EB` | Borders, dividers, card outlines |
| gray-300 | `#D1D5DB` | Stronger borders, disabled |
| gray-400 | `#9CA3AF` | Placeholder text, icons |
| gray-500 | `#6B7280` | Secondary text |
| gray-600 | `#4B5563` | Body text on light |
| gray-700 | `#374151` | Strong secondary text |
| gray-800 | `#1F2937` | Dark UI surfaces, near-headline |
| brand-dark | `#171C21` | Darkest text / dark-mode surface |

## Accent & support colors

The orange `#F26522` is the single confirmed brand accent. The site also uses a
broad set of decorative hues inside product illustrations (blues, greens,
purples) to represent different tools/agents. Treat those as **illustrative
only**, not as brand palette. Do not introduce them as primary design colors
unless mirroring a real product UI.

| Role | HEX | Status |
|------|-----|--------|
| Orange accent | `#F26522` | **[confirmed]** |
| Orange tint (light fill) | `#FFF4E5` | **[DEFINIR]** approximate; confirm official tint |
| Orange deep (hover/press) | **[DEFINIR]** | Confirm official darker orange |
| Success / positive | `#00C758` | **[DEFINIR]** seen in product UI; confirm if brand-official |
| Error / negative | `#E02424` **[confirmed]** | From site `--color-error`. |
| Secondary brand accent | **[DEFINIR]** | Confirm whether a second brand color exists |

## Usage rules

- **Default scheme:** white/off-white background, `#171C21` text, gray neutrals
  for structure — **monochrome by default**. Add orange only if one element
  genuinely needs to pop.
- **Accent budget:** at most ~5–10% of the canvas in orange, and often **0%**.
  One CTA, glow, or highlighted chip — never a background or a second accent.
- **Text on light:** use `#171C21` for headlines/body; `#6B7280` for captions
  and secondary text.
- **Text on orange:** use `#FFFFFF` for text sitting on a solid `#F26522` fill.
- **Borders & cards:** `#E5E7EB` borders on `#FFFFFF`/`#F3F4F6` surfaces.
- **Dark sections (optional, not default):** if a dark panel is needed, use
  `#171C21` as the surface with `#FFFFFF` text and orange accent. Use sparingly.

## Contrast / accessibility

Target WCAG AA (≥ 4.5:1 for body text, ≥ 3:1 for large text/UI).

| Pair | Contrast | Verdict |
|------|----------|---------|
| `#171C21` on `#FFFFFF` | ~16.9:1 | ✅ Excellent (headline & body) |
| `#374151` on `#FFFFFF` | ~10.3:1 | ✅ Strong (secondary text) |
| `#6B7280` on `#FFFFFF` | ~4.8:1 | ✅ AA for body, fine for captions |
| `#FFFFFF` on `#F26522` | ~3.1:1 | ⚠️ Large text / UI only — not small body |
| `#171C21` on `#F26522` | ~5.4:1 | ✅ Prefer dark text on orange for small copy |

Rule of thumb: for text **on** the orange accent, prefer white for large bold
headlines and dark `#171C21` for smaller copy. Never put `#9CA3AF` or lighter
text on white for anything that must be read.

## Quick reference (copy-paste)

```
Accent orange   #F26522
Primary text    #171C21
Background       #FFFFFF
Off-white        #FAFAFA
Border           #E5E7EB
Secondary text   #6B7280
Error            #E02424
```
