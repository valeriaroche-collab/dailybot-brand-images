# Workflow — Create an Image (from scratch)

End-to-end flow for producing a new Dailybot image. Follow in order; each step
names the file(s) to consult and the decision to make.

## Steps

1. **Analyze the brief & copy.** → `prompting/copy-analysis.md`
   - Decide: topic, audience, goal, mandatory elements. Produce the copy brief
     (eyebrow, headline, subhead, CTA, meta, "must show").
   - If info is missing, infer a default and flag the assumption.

2. **Pick the post type.** → `post-types/*`
   - Match the brief to a recipe (announcement / feature / integration /
     customer-story / hiring / webinar). Note mandatory elements for that type.

3. **Pick platform & layout.** → `layouts/*` + `editor/canvas-structure.md`
   - Lock the exact canvas size, safe zones, and a layout skeleton (stacked /
     two-column / hero / editorial-minimal).

4. **Load the matching template.** → `templates/*`
   - Fill the template fields with the copy brief. This is your spec sheet.

5. **Apply the brand system.** → `brand/*`
   - Confirm palette (monochrome-first + ≤ one orange accent), type (Silka),
     components (cards/shadows/radii), and whether to use the mascot.

6. **Build the visual concept.** → `prompting/visual-concepts.md`
   - Choose a direction (product-UI / editorial-minimal / character-accent) and
     write the concept in words. Reject any anti-concept.

7. **Write the generation prompt & generate.** → `prompting/image-generation.md`
   - Include subject, layout, brand style block, palette, tech, negatives.
   - Keep text short/placeholdered; plan to composite real logo/mascot.

8. **Review composition.** → `editor/editor-rules.md`
   - Run the review pass: one focal point, real layout, light & on-brand,
     hierarchy, margins/safe zones, contrast, no "never do this" items.

9. **Refine & post-edit.** → `prompting/editing-rules.md`
   - Re-typeset real Silka text, composite real assets, fix palette to
     monochrome + one accent, clean the composition.

10. **Export & deliver.** → `editor/export-rules.md`
    - Correct format/size/sRGB, file name convention, agreed destination folder.
    - See `workflows/export-image.md` for the export-only checklist.

## Decision quick-reference

- Showing the product? → product-UI concept + feature/integration recipe.
- Big simple news? → editorial-minimal + announcement recipe.
- Culture/hiring/kudos? → character-accent (mascot) + hiring/customer recipe.
- Which size? → the platform in `layouts/*`.
- Any color beyond black/white/gray? → only if one element must pop
  (`brand/color-palette.md`).

## Definition of done

The image passes the `editor/editor-rules.md` review pass, uses real composited
assets, follows the monochrome-first brand, matches a `examples/Good_Examples/*`
direction, and is exported per `editor/export-rules.md`.
