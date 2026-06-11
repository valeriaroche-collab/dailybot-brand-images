# Editor — Composition Rules

Rules for assembling a Dailybot image once the canvas, copy, and brand are set.
These govern layout quality. Apply them while composing and again at review.

## Layout

- **Start from a grid skeleton** (stacked, two-column, or hero card — see
  `editor/canvas-structure.md`). Never place elements free-hand.
- **One focal point.** The headline or hero visual leads; everything else
  supports. If two elements compete, shrink, mute, or move one.
- **Strong structure, not centered text.** Default to left-aligned, grid-snapped
  blocks. Reserve full centering for badges, single CTAs, or symmetric lockups.
- **Group related elements** (eyebrow + headline + body form one block; CTA +
  meta form another). Keep clear gaps between groups.

## Alignment

- Pick one alignment per block and hold it. Left-align is the default.
- Share edges: headline, body, and CTA left edges should line up on the same
  grid column.
- Optical alignment beats mathematical: nudge so it *looks* aligned (punctuation,
  round shapes, icons may need slight overhang).
- Align the logo and eyebrow to the margin, not floating mid-air.

## Hierarchy

- Establish order: **headline → subhead → body → CTA → meta**. Size, weight, and
  color should make this order obvious at a glance.
- Only **one display/H1** per image. Don't let a subhead rival it.
- Use the brand accent (`#F26522`) to mark the single most important element
  (CTA or one highlight) — accent ≤ ~10% of the canvas.
- Limit to ≤ 3 active type sizes and ≤ 2 weights (see `brand/typography.md`).

## Balance & whitespace

- **Whitespace is a feature.** Don't fill every pixel; let the layout breathe.
- Balance visual weight across the canvas — a heavy headline block on the left
  pairs with a visual/card on the right or below.
- Respect margins and safe zones; nothing essential touches the edge.
- Avoid awkward gaps and orphaned elements; distribute negative space evenly.

## Color & depth

- Light background by default; `#171C21` text; orange as the single accent.
- Add depth with soft shadows and rounded cards, never harsh shadows or glows.
- Keep contrast strong (WCAG AA) — re-check text on orange and on gray fills.
- Don't introduce decorative colors that aren't in the palette
  (`brand/color-palette.md`), except inside a faithful product-UI motif.

## Imagery, logo & mascot

- **Logo:** present but quiet — corner or header, on a clear area, at consistent
  size. Never stretched, recolored, or on a busy background.
- **Product motifs** (report cards, chat bubbles, check-in rows) are encouraged
  as the content visual — they make it unmistakably Dailybot.
- **Mascot:** optional accent (10–25%), placed at an edge/corner with purpose
  (see `brand/character-guide.md`). Not the hero on serious/data posts.
- Any photo/illustration sits inside a rounded card or panel, aligned to the grid.

## Text handling

- Keep headlines to ~7–12 words; break lines deliberately at sense boundaries.
- Body copy: ~40–70 characters per line; never a wall of text on a social image.
- Maintain comfortable line-height (`brand/typography.md`) and paragraph gaps.
- Ensure text never overlaps a busy part of an image without a backing panel.

## Never do this

- ❌ Centered text floating on an empty/void background as the whole design.
- ❌ Full-orange or default full-dark backgrounds.
- ❌ More than one primary CTA, or competing focal points.
- ❌ Neon glows, lens flares, hard black drop shadows, noisy textures.
- ❌ Stretched/skewed/recolored logo or mascot.
- ❌ Text touching the edge or inside a platform crop/safe zone.
- ❌ Off-palette decorative colors, gradients used as full backgrounds.
- ❌ More than two type families; decorative/script/slab display fonts.
- ❌ Cramming every slot — leave whitespace.

## Review pass (do before export)

1. **One focal point?** The headline/hero clearly wins.
2. **Real layout?** Grid-based, not centered-text-on-void.
3. **Light & on-brand?** White/light bg, `#171C21` text, orange as accent only.
4. **Hierarchy reads** in the right order at a glance.
5. **Margins & safe zones** respected; nothing clipped.
6. **Contrast** passes AA; text legible at thumbnail size.
7. **Logo present, mascot purposeful**, both on-brand.
8. **No "never do this" items** present.

If any check fails, fix it before handing to `export-rules.md`.
