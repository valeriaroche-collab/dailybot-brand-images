# Dailybot — Typography

Type rules for every Dailybot image. Values marked **[confirmed]** were extracted
from the live site; **[DEFINIR]** must be confirmed by the brand owner.

## Type families

| Role | Family | Status |
|------|--------|--------|
| Primary (headlines, UI, most copy) | **Silka** | **[confirmed]** — site loads Silka with full weight range |
| Secondary (long-form body / accessibility) | **Atkinson Hyperlegible** | **[confirmed]** — site loads it as a secondary face |
| Monospace (code, metrics, terminal motifs) | system mono (ui-monospace, SF Mono, Menlo) | **[confirmed]** fallback stack; confirm if a branded mono exists **[DEFINIR]** |

**Silka weights available:** Thin, ExtraLight, Light, Regular, Medium,
SemiBold, Bold, Black.

If Silka is unavailable in the generation/editing tool, substitute a clean
geometric grotesque (e.g. Inter, or a similar humanist sans) and flag it — do
not silently swap to a serif or a decorative font.

## When to use which

- **Silka** — default for everything: headlines, subheads, buttons, labels,
  short body, captions, UI chrome inside product motifs.
- **Atkinson Hyperlegible** — only for dense, long-form body text where extra
  legibility helps (rare in social images). Keep one family per image when
  possible.
- **Mono** — only for code snippets, metrics, timestamps, or terminal/CLI motifs
  that mirror the real product.

## Hierarchy

Use a clear, limited hierarchy. Avoid more than 3 active levels per image.

| Level | Font / weight | Purpose | Suggested size* | Line-height |
|-------|---------------|---------|-----------------|-------------|
| Display | Silka Bold / Black | Hero statement, 1 per image | 64–120 px | 1.0–1.1 |
| Title (H1) | Silka Bold / SemiBold | Main headline | 40–64 px | 1.1 |
| Subtitle (H2) | Silka SemiBold / Medium | Supporting headline | 28–40 px | 1.2 |
| Body | Silka Regular / Medium | Description, supporting copy | 18–24 px | 1.4–1.5 |
| Label / eyebrow | Silka SemiBold, UPPERCASE, tracked | Category tag above title | 13–16 px | 1.2 |
| Caption / meta | Silka Regular | Dates, handles, footnotes | 12–14 px | 1.3 |

\* Sizes assume a 1080–1200 px wide canvas. Scale proportionally for other
canvas sizes (see `editor/canvas-structure.md`). Treat as ratios, not absolutes.

## Weight & color pairing

- Headlines: **Silka Bold/SemiBold** in `#171C21`.
- Body / secondary: **Silka Regular** in `#374151` or `#6B7280`.
- Eyebrow labels: **Silka SemiBold**, UPPERCASE, letter-spacing ~0.08em, in
  `#F26522` or `#6B7280`.
- Text on orange fills: white for large/bold, `#171C21` for small copy.

## Spacing & alignment

- **Left-align** headlines and body by default — supports strong layouts.
  Centered text only for badges, CTAs, or symmetric hero lockups.
- Keep line length comfortable: ~7–12 words per line for headlines, ~40–70
  characters for body.
- Letter-spacing: tighten display/headlines slightly (−0.01 to −0.02em); track
  out small uppercase labels (+0.06 to +0.1em). Default body: 0.
- Paragraph spacing ≥ 0.75× the body line-height.

## Do / Don't

- ✅ Stick to Silka; keep ≤ 3 sizes and ≤ 2 weights active per image.
- ✅ Make the headline unmistakably the largest, boldest element.
- ✅ Left-align for editorial, structured layouts.
- ❌ No more than two type families in one image.
- ❌ No all-caps body paragraphs; reserve caps for short labels.
- ❌ No condensed, script, slab-serif, or decorative display fonts.
- ❌ No center-aligned multi-line body copy as the main content.
- ❌ Don't let subhead/body rival the headline in size or weight.
