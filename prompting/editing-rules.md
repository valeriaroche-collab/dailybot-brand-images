# Prompting — Editing Rules

How to refine a generated image and apply post-edits before export. This is
step 7 of the SKILL workflow, paired with `editor/editor-rules.md` (composition)
and feeding into `editor/export-rules.md` (export).

## When to edit vs. regenerate

- **Edit** when the layout and style are right but details are off (text, logo,
  small color/crop fixes). Faster and more on-brand.
- **Regenerate** when the composition is fundamentally wrong (off-brand style,
  wrong concept, dark/neon drift, garbled core layout). Fix the prompt first
  (`image-generation.md`), don't patch a broken base.

## Standard post-edit pass

Do these edits on almost every generated base:

1. **Replace text with real Silka type.** Generators garble text — overlay the
   real headline, subhead, CTA, and meta using Silka (or the approved
   substitute). Match the hierarchy in `brand/typography.md`.
2. **Composite the real logo (deterministic).** Never keep a generated logo —
   the generator always invents a wrong mark. Use the helper to overlay the
   official asset:
   ```bash
   # one-time: create a venv with Pillow
   python3 -m venv .venv && .venv/bin/pip install Pillow
   # light bg → black logo, top-right, cover any generated mark
   .venv/bin/python editor/composite-logo.py <base.png> --out <final.png> \
       --variant black --corner top-right --width-pct 7 --cover
   # dark panel → white logo
   .venv/bin/python editor/composite-logo.py <base.png> --variant white --cover
   ```
   Uses `assets/logo-black.png` (light bg) / `assets/logo-white.png` (dark).
   `--cover` paints clear space to hide a mark the generator drew. Adjust
   `--corner`, `--width-pct` (≈6–8), and `--margin-pct` to taste.
   For an **app avatar inside a card** ("Dailybot · APP"), generate the slot
   empty and drop the real mark at an explicit position:
   ```bash
   .venv/bin/python editor/composite-logo.py <base.png> --out <final.png> \
       --variant black --x-pct 50.7 --y-pct 24.6 --width-pct 6
   ```
   (`--x-pct/--y-pct` = logo center as % of the canvas; tune to the slot.)
   Real mark shape: a dark circle + two white vertical pill eyes + a small
   detached dot at the upper-left — never a squircle or a blue/colored robot.
3. **Composite the real mascot** (if used). Use `assets/main_character.png` or
   the ninja variant; size 10–25%, placed per `brand/character-guide.md`. Remove
   any generator-invented robot.
4. **Fix the palette.** Force background to white/`#FAFAFA`, text to `#171C21`,
   and keep accents to a single restrained orange `#F26522`. Desaturate stray
   decorative colors the generator added.
5. **Clean the composition.** Re-align to the grid, fix margins/safe zones,
   remove artifacts, balance whitespace (`editor/editor-rules.md`).

## Fine-tuning rules

- **Type:** keep ≤ 3 sizes / ≤ 2 weights; left-align; headline clearly dominant.
- **Accent budget:** ≤ ~10% orange; one CTA/highlight only.
- **Shadows:** soft, low-opacity, neutral. Remove hard/black/colored shadows.
- **Edges:** crisp UI and text; no blur on cards, borders, or logos.
- **Contrast:** re-check AA, especially text on orange and on gray fills.
- **Crop:** fit the exact target ratio; never stretch/skew to fit.

## Common defects → fix

| Defect (often from generator) | Fix |
|-------------------------------|-----|
| Garbled / misspelled text | Delete; re-typeset in Silka |
| Invented robot / wrong mascot | Remove; composite real asset |
| Dark or neon drift | Recolor bg to white; strip glows; or regenerate |
| Too many colors | Desaturate to monochrome + one accent |
| Centered-text-on-void | Rebuild layout on a grid (`editor/`) |
| Logo distorted/recolored | Replace with `assets/logo-*.png` |
| Blue/colored robot avatar in a card | Replace with the black/white logo mark |
| Busy / cluttered | Remove elements; add whitespace; one focal point |
| Soft/blurry UI edges | Sharpen or re-typeset crisp vector elements |

## Edit-prompt phrasing (for inpaint / instruct-edit tools)

Be surgical and name the brand target:

- "Replace the headline with clean geometric sans-serif text reading '<copy>',
  near-black #171C21, left-aligned."
- "Change the background to solid white; remove all glow and neon."
- "Remove the 3D robot; leave empty space in that corner."
- "Recolor the button to orange #F26522 with white text; keep edges crisp."
- "Reduce colors to black, white, and gray with a single orange accent."

## Final check before export

Run the `editor/editor-rules.md` review pass again, then confirm:
1. All text is real, correctly spelled Silka — not generated.
2. Real logo (and mascot, if any) composited; no invented robot.
3. White/light bg, `#171C21` text, single orange accent ≤ 10%.
4. Grid, margins, safe zones, contrast all pass.
5. Matches a `examples/Good_Examples/*` direction, not `Bad_Examples/*`.

Then proceed to `editor/export-rules.md`.
