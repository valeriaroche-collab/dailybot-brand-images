# Workflow — Edit / Revise an Image

Flow for revising an existing image against a change request (e.g. "swap the
headline," "make the logo bigger," "fix the colors"). Follow in order.

## Steps

1. **Understand the request & current state.**
   - Identify exactly what to change and what must stay. Note the platform/size
     and post type so edits stay consistent (`layouts/*`, `post-types/*`).

2. **Classify the edit.** → `prompting/editing-rules.md` ("edit vs. regenerate")
   - **Surgical edit** (text, logo, color, crop, small layout): proceed to edit.
   - **Fundamental problem** (off-brand style, wrong concept, dark/neon drift,
     broken layout): fix the prompt and regenerate via `workflows/create-image.md`
     instead of patching.

3. **Apply the change against the brand.** → `brand/*`
   - Keep the brand constraints intact: monochrome-first + ≤ one orange accent,
     Silka type, soft shadows/rounded cards, light background.
   - For text changes: re-typeset in real Silka (`brand/typography.md`).
   - For logo/mascot: use the real assets (`assets/logo-*.png`,
     `assets/main_character.png`) — never a generated version.

4. **Re-balance the composition.** → `editor/editor-rules.md`
   - After the change, re-check focal point, alignment, hierarchy, margins/safe
     zones, whitespace, and contrast. Fix anything the edit knocked off.

5. **Run the review pass.** → `editor/editor-rules.md`
   - Confirm the image still passes all checks and matches a
     `examples/Good_Examples/*` direction.

6. **Re-export.** → `editor/export-rules.md` / `workflows/export-image.md`
   - Bump the version suffix (`_v2`, …) and keep the naming convention.

## Common requests → where to act

| Request | Action |
|---------|--------|
| "Change the headline/copy" | Re-typeset Silka text (`editing-rules.md`, `typography.md`) |
| "Make the logo bigger / move it" | Re-composite `assets/logo-*.png`; keep clear space |
| "Fix the colors / too colorful" | Force monochrome + one accent (`color-palette.md`) |
| "It looks too dark / neon" | Recolor bg to white, strip glow — or regenerate |
| "Wrong robot / add the mascot" | Remove invented robot; composite `main_character.png` |
| "Different platform/size" | Re-layout for the new canvas (`layouts/*`) |
| "Resize for carousel" | Keep consistent margins/scale across pages (`layouts/*`) |

## Definition of done

The requested change is applied, the brand constraints are intact, the
composition still passes the review pass, and the file is re-exported with an
incremented version.
