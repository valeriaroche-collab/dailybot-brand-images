# Dailybot Brand Image Skill

A Cursor Agent Skill that turns a content idea into a polished, on-brand Dailybot
marketing image (social posts, blog headers, feature launches, integrations,
customer stories, hiring, webinars). The agent reads `SKILL.md` (an orchestrator)
and follows the specialized rule files for brand, layout, post type, prompting,
editing, and export.

## What's inside

```
SKILL.md            # orchestrator: when to use + workflow + index
brand/              # visual principles, color, type, design system, character
editor/             # canvas sizes, composition rules, export rules, composite-logo.py
layouts/            # per-platform sizes & templates (instagram, linkedin, twitter, blog)
post-types/         # content recipes (announcements, feature, integration, …)
prompting/          # copy analysis, visual concepts, image generation, editing
templates/          # fill-in templates per post type
workflows/          # end-to-end create / edit / export flows
assets/             # brand assets (logos, mascot) — source of truth
examples/           # good / bad reference images
requirements.txt    # Python deps for the logo compositing helper
```

## For your agent: install like this

Paste this to your Cursor agent (it's deterministic — exact path + setup):

> Clone this repo into `~/.cursor/skills/dailybot-brand-images` and then run
> `bash install.sh`:
> https://github.com/valeriaroche-collab/dailybot-brand-images

Then reload Cursor. Ask for a Dailybot image and the skill activates.
(Image *generation* requires your agent's image tool; the `bash install.sh`
venv step is only for the logo-compositing helper.)

## Install

Just tell your agent: **"Install this skill"** and give it this repo URL. The
agent runs the one-liner below (clone into Cursor's skills folder + set up the
logo helper). After that, the skill auto-activates whenever you ask for a
Dailybot image.

```bash
git clone https://github.com/valeriaroche-collab/dailybot-brand-images.git \
  ~/.cursor/skills/dailybot-brand-images \
  && cd ~/.cursor/skills/dailybot-brand-images \
  && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

Or run the bundled installer after cloning anywhere:
```bash
bash install.sh
```

### Alternatives
- **Team (zero install):** commit the folder into your project repo at
  `.cursor/skills/dailybot-brand-images/` — everyone who opens the repo gets it.
- **Remote Rule (no clone):** Cursor → **Settings → Rules → Add Rule →
  Remote Rule (GitHub)** → paste the repo URL.

> Cursor auto-discovers skills in `~/.cursor/skills/<name>/` (personal) or
> `.cursor/skills/<name>/` (project). The folder must be named
> `dailybot-brand-images` (matching `name:` in `SKILL.md`).

The `python3 -m venv` step is only needed for `editor/composite-logo.py`, which
overlays the real logo onto generated images.

## Usage

Ask your agent in natural language, e.g.:
- "Make a LinkedIn post announcing our Linear integration."
- "Design a blog header about async standups."
- "We're hiring a backend engineer — make a hiring graphic."

The agent follows `workflows/create-image.md`: analyze copy → pick post type →
pick platform/layout → apply brand → build concept → generate → review → composite
the real logo → export.

## Notes / open items

Some brand facts are marked `[DEFINIR]` in the files (e.g. exact orange tints,
official icon set, canonical mascot variant, export destination folder, partner
logo usage). Fill these in before heavy production use.
