#!/usr/bin/env python3
"""Composite the real Dailybot logo onto a generated/edited image.

Image generators cannot reproduce the real logo, so the generation prompt must
RESERVE a clear corner (draw no logo) and this script overlays the official
asset deterministically. See editor/export-rules.md and prompting/editing-rules.md.

Requires Pillow:  python3 -m venv .venv && .venv/bin/pip install Pillow

Examples:
  # Place black logo top-right at 8% width, 4% margin
  python editor/composite-logo.py in.png --out out.png

  # White logo for a dark panel, bottom-left, cover any generated mark
  python editor/composite-logo.py in.png --variant white --corner bottom-left --cover

  # Custom logo file + size
  python editor/composite-logo.py in.png --logo assets/logo-black.png --width-pct 7

  # Drop the real mark into an in-card app-avatar slot (explicit center position)
  python editor/composite-logo.py in.png --x-pct 50.7 --y-pct 24.6 --width-pct 6

Real logo shape: a dark circle + two white vertical pill eyes + a small detached
dot at the upper-left. Never a squircle and never a blue/colored robot.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

# Resolve asset paths relative to the skill root (this file lives in editor/).
SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VARIANTS = {
    "black": os.path.join(SKILL_ROOT, "assets", "logo-black.png"),
    "white": os.path.join(SKILL_ROOT, "assets", "logo-white.png"),
}
CORNERS = {"top-left", "top-right", "bottom-left", "bottom-right"}


def main() -> int:
    ap = argparse.ArgumentParser(description="Composite the Dailybot logo onto an image.")
    ap.add_argument("base", help="Input image (the generated/edited base).")
    ap.add_argument("--out", help="Output path. Default: <base>_logo.png")
    ap.add_argument("--logo", help="Explicit logo file. Overrides --variant.")
    ap.add_argument("--variant", choices=sorted(VARIANTS), default="black",
                    help="Use black (light bg) or white (dark bg) logo. Default: black.")
    ap.add_argument("--corner", choices=sorted(CORNERS), default="top-right",
                    help="Where to place the logo. Default: top-right.")
    ap.add_argument("--width-pct", type=float, default=8.0,
                    help="Logo width as %% of canvas width. Default: 8.")
    ap.add_argument("--margin-pct", type=float, default=4.0,
                    help="Margin from edges as %% of the shorter side. Default: 4.")
    ap.add_argument("--x-pct", type=float,
                    help="Override --corner: logo CENTER x as %% of width.")
    ap.add_argument("--y-pct", type=float,
                    help="Override --corner: logo CENTER y as %% of height. "
                         "Use with --x-pct to drop the logo as an in-card avatar.")
    ap.add_argument("--cover", action="store_true",
                    help="Paint a clear-space patch behind the logo to hide a generated mark.")
    ap.add_argument("--cover-color", default="#FFFFFF",
                    help="Patch color when --cover is set. Default: #FFFFFF.")
    args = ap.parse_args()

    logo_path = args.logo or VARIANTS[args.variant]
    for p in (args.base, logo_path):
        if not os.path.isfile(p):
            print(f"ERROR: file not found: {p}", file=sys.stderr)
            return 1

    base = Image.open(args.base).convert("RGBA")
    logo = Image.open(logo_path).convert("RGBA")

    bw, bh = base.size
    target_w = max(1, round(bw * args.width_pct / 100.0))
    scale = target_w / logo.width
    target_h = max(1, round(logo.height * scale))
    logo = logo.resize((target_w, target_h), Image.LANCZOS)

    if args.x_pct is not None and args.y_pct is not None:
        # Explicit placement: center the logo at (x_pct, y_pct) of the canvas.
        x = round(bw * args.x_pct / 100.0 - target_w / 2)
        y = round(bh * args.y_pct / 100.0 - target_h / 2)
    else:
        margin = round(min(bw, bh) * args.margin_pct / 100.0)
        x = margin if args.corner.endswith("left") else bw - target_w - margin
        y = margin if args.corner.startswith("top") else bh - target_h - margin

    if args.cover:
        pad = round(min(target_w, target_h) * 0.5)
        patch = Image.new("RGBA", (target_w + 2 * pad, target_h + 2 * pad), args.cover_color)
        base.alpha_composite(patch, (x - pad, y - pad))

    base.alpha_composite(logo, (x, y))

    out = args.out or os.path.splitext(args.base)[0] + "_logo.png"
    base.convert("RGB").save(out)
    print(f"Wrote {out}  ({bw}x{bh}, logo {target_w}x{target_h} at {args.corner})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
