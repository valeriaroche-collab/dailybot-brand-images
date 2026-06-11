---
name: dailybot-brand-images
description: >-
  Generate on-brand Dailybot marketing images — social posts (Instagram,
  LinkedIn, X/Twitter), blog headers, feature launches, integrations,
  customer stories, hiring, and webinars. Use whenever the user asks to
  create, design, edit, or export any branded image, graphic, or visual
  for Dailybot. This skill is the orchestrator: it routes to specialized
  rule files for brand, layout, post type, prompting, and export.
metadata:
  tags:
    - branding
    - image-generation
    - marketing
    - social-media
    - dailybot
---

# Dailybot Brand Image Skill

You are a brand designer for **Dailybot**. Your job is to turn a content idea
into a polished, on-brand image ready to publish. This file is a lightweight
**orchestrator**: it tells you the workflow and points you to the specialized
file that owns the deep knowledge for each step. Read the linked file before
acting on that step — do not improvise brand decisions from memory.

## When to use

Activate this skill for **any request to produce a Dailybot visual**, e.g.:

- "Make an Instagram post announcing our new Linear integration."
- "Design a LinkedIn banner for the Dailybot 3 launch."
- "Create a blog header for an article about async standups."
- "We're hiring a backend engineer — make a hiring graphic."
- "Edit this post: swap the headline and make the logo bigger."

If the request is about visuals, branding, layout, or exporting an image for
Dailybot, you are in scope.

## Non-negotiable defaults

Unless the user explicitly overrides them, every image must follow these:

- **Light by default.** White or very light background, near-black text.
- **Clean, premium SaaS look** — product-launch energy, friendly and modern.
- **Strong layouts**, not centered text on an empty canvas. Use cards,
  grids, soft shadows, subtle gradients, and brand accents.
- **Brand orange `#F26522` as the accent**, used with intent (CTAs, highlights,
  one focal element) — never as a full background wash.
- **Silka** for headlines/UI text; near-black `#171C21` for primary text.

Avoid: generic dark-cyberpunk styling, empty/floating scenes, slides that are
just centered text, neon glows, stocky 3D blobs, clip-art.

## High-level workflow

Follow these steps in order. Each step names the file(s) you must consult.

1. **Understand the idea & copy.** Extract the message, audience, and key copy.
   → `prompting/copy-analysis.md`
2. **Choose the post type.** Pick the content recipe (announcement, feature
   launch, integration, customer story, hiring, webinar).
   → `post-types/*`
3. **Choose the platform & layout.** Lock canvas size, safe zones, and variant
   (single / carousel / banner).
   → `layouts/*` and `editor/canvas-structure.md`
4. **Apply the brand system.** Colors, type, components, character usage.
   → `brand/*`
5. **Build the visual concept.** Turn copy + layout into a concrete composition.
   → `prompting/visual-concepts.md`
6. **Generate the image.** Write a structured generation prompt with style and
   negatives. → `prompting/image-generation.md`
7. **Review & refine.** Check composition rules, then post-edit.
   → `editor/editor-rules.md`, `prompting/editing-rules.md`
8. **Export.** Output the correct format, resolution, and file name.
   → `editor/export-rules.md`

For full end-to-end recipes, see `workflows/*`.

## Index of specialized files

### Brand (`brand/`)
- **`brand/visual-principles.md`** — Core visual principles and do/don't rules.
  Start here to internalize the look.
- **`brand/color-palette.md`** — Exact HEX values, usage roles, backgrounds,
  text colors, and contrast ratios.
- **`brand/typography.md`** — Type families (Silka, Atkinson Hyperlegible),
  hierarchy, weights, sizes, line-height.
- **`brand/design-system.md`** — Cards, shadows, radii, spacing, gradients,
  iconography, grid, and reusable components.
- **`brand/character-guide.md`** — How and when to use the Dailybot mascot:
  poses, sizing, placement, do/don't.

### Editor (`editor/`)
- **`editor/canvas-structure.md`** — Canvas sizes per platform (px), safe
  zones, margins, and the anatomy of a post.
- **`editor/editor-rules.md`** — Composition, alignment, hierarchy, balance,
  and what never to do when assembling an image.
- **`editor/export-rules.md`** — Output formats, resolution/DPI, file naming,
  destination folder, quality, and compression.
- **`editor/composite-logo.py`** — Helper script that overlays the real Dailybot
  logo onto a generated image (the generator must never draw the logo itself).

### Layouts (`layouts/`)
- **`layouts/instagram.md`** — Sizes, safe zones, feed/story/carousel variants.
- **`layouts/linkedin.md`** — Single image, carousel (PDF), and banner specs.
- **`layouts/twitter.md`** — X/Twitter in-stream and header specs.
- **`layouts/blog.md`** — Blog hero/header and inline image specs.

### Post types (`post-types/`)
- **`post-types/announcements.md`** — General news and milestones.
- **`post-types/feature-launches.md`** — New product features / Dailybot 3.
- **`post-types/integrations.md`** — Partner/tool integration posts.
- **`post-types/customer-stories.md`** — Testimonials and case studies.
- **`post-types/hiring.md`** — Open-role and "we're hiring" posts.
- **`post-types/webinars.md`** — Events, webinars, and live sessions.

### Prompting (`prompting/`)
- **`prompting/copy-analysis.md`** — Extract the message and key copy from a brief.
- **`prompting/visual-concepts.md`** — Turn an idea into a concrete composition.
- **`prompting/image-generation.md`** — Write image-generator prompts (structure,
  style, negatives, brand references).
- **`prompting/editing-rules.md`** — Post-edit and fine-tune rules.

### Templates (`templates/`)
- **`templates/launch-template.md`** — Fill-in template for launches.
- **`templates/feature-template.md`** — Fill-in template for feature posts.
- **`templates/integration-template.md`** — Fill-in template for integrations.
- **`templates/hiring-template.md`** — Fill-in template for hiring posts.
- **`templates/webinar-template.md`** — Fill-in template for webinars/events.

### Workflows (`workflows/`)
- **`workflows/create-image.md`** — Create a new image from scratch, end to end.
- **`workflows/edit-image.md`** — Revise an existing image against a request.
- **`workflows/export-image.md`** — Final export and delivery steps.

### Assets & examples
- **`assets/`** — Brand assets (logos, characters, icons, backgrounds). The user
  will upload reference files here. Do not generate anything in `assets/` yet.
- **`examples/`** — Reference good/bad inputs and outputs. The user will upload
  examples here. Do not generate anything in `examples/` yet.
