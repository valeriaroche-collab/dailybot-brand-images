# Workflow — Export & Deliver

Export-only flow once an image has passed review. The deep rules live in
`editor/export-rules.md`; this is the operational checklist.

## Steps

1. **Confirm review passed.** → `editor/editor-rules.md`
   - Do not export an image that fails the review pass. Fix first.

2. **Confirm specs.** → `editor/canvas-structure.md` + `layouts/*`
   - Exact pixel size and aspect ratio for the target platform/variant.

3. **Choose format.** → `editor/export-rules.md`
   - PNG (default, text/UI), JPG (photographic), PDF (LinkedIn carousel), SVG
     (true vector only). Motion is **[DEFINIR]**.

4. **Set color & quality.**
   - sRGB. Verify brand colors survived (text `#171C21`, accent `#F26522` if
     used). PNG-24 / JPG 85–90. Optimize losslessly; keep under size limits.

5. **Name the file.** → `editor/export-rules.md` convention
   ```
   dailybot_<post-type>_<platform>_<short-slug>_<size>[_v<n>].<ext>
   ```
   - Carousels: number pages `_p01`, `_p02`, … in order.

6. **Save to the destination.**
   - Save to the agreed output folder (**[DEFINIR]** canonical exports folder).
   - Do **not** write into `assets/` (source brand assets) or overwrite
     `examples/` references.
   - Keep editable source files; deliver flattened exports.

7. **Deliver & log.**
   - Hand off the export(s). If multiple sizes/platforms were requested, export
     each from source (don't upscale/stretch one into another).

## Export checklist

1. Passed review (`editor-rules.md`).
2. Exact size & aspect ratio (no stretching).
3. Correct format (PNG default).
4. sRGB; brand colors verified.
5. Optimized; under platform/size limits.
6. File name follows the convention.
7. Saved to the agreed folder; sources retained.
8. Carousel pages numbered and ordered.
