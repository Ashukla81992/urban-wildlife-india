#!/usr/bin/env python3
"""
watermark.py — Urban Wildlife India
====================================
Batch-processes raw photos:
  1. Adds a semi-transparent watermark (bottom-right corner).
  2. Converts to WebP at configurable quality.
  3. Drops output into content/gallery/<slug>/ as a page bundle
     so Hugo can pick them up as image resources.

Usage
-----
  ~/venv/bin/python3 scripts/watermark.py

Folder layout expected:
  raw_photos/
      leopard-on-boundary-wall.jpg
      peacock-in-parking-lot.png
      ...

Generates:
  content/gallery/
      leopard-on-boundary-wall/
          index.md          ← stub front matter (edit manually)
          cover.webp        ← watermarked, web-ready image
      ...

Shared venv: /Users/a0s10ik/ExternalSoftware/GenrativeModels/shared_venv
             Activate: source ~/Personal\ Repos/ContentVideoGenrator/activate_shared_venv.sh
"""

import os
import sys
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# ── Configuration ─────────────────────────────────────────────────────────────
INPUT_DIR      = Path("raw_photos")
GALLERY_DIR    = Path("content/gallery")
WATERMARK_TEXT = "@urbanwildlifeindia"   # change to your handle
WEBP_QUALITY   = 85
FONT_RATIO     = 1 / 35                  # font size = image_width / 35
MARGIN         = 24                      # px from edges
# ──────────────────────────────────────────────────────────────────────────────

SUPPORTED = {".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"}


def load_font(size: int) -> ImageFont.FreeTypeFont:
    """Try system fonts in priority order, fall back to PIL default."""
    candidates = [
        # macOS
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf",
        # Linux CI
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def _bold_font(size: int) -> ImageFont.FreeTypeFont:
    for path in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return load_font(size)


def add_watermark(img: Image.Image, text: str = WATERMARK_TEXT, year: int | None = None) -> Image.Image:
    """Burn a signature block into the bottom-right corner:

        ◆  URBAN WILDLIFE INDIA
           © 2026 @urbanwildlifeindia · All rights reserved

    The diamond logo and both lines are drawn in semi-transparent white over a soft
    shadow, so they stay legible on bright and dark backgrounds.
    """
    from datetime import date
    from PIL import ImageFilter

    year = year or date.today().year
    img = img.convert("RGBA")
    W, H = img.size
    unit = max(12, int(min(W, H) * 0.028))           # scales with the photo
    title_font = _bold_font(unit)
    small_font = load_font(max(10, int(unit * 0.62)))
    title = "URBAN WILDLIFE INDIA"
    line2 = f"\u00a9 {year} {text} \u00b7 All rights reserved"

    probe = ImageDraw.Draw(img)
    tb = probe.textbbox((0, 0), title, font=title_font)
    sb = probe.textbbox((0, 0), line2, font=small_font)
    logo = int(unit * 1.5)
    gap = int(unit * 0.5)
    block_w = logo + gap + max(tb[2] - tb[0], sb[2] - sb[0])
    block_h = max(logo, (tb[3] - tb[1]) + int(unit * 0.35) + (sb[3] - sb[1]))
    margin = max(MARGIN, int(unit * 1.2))
    x0, y0 = W - block_w - margin, H - block_h - margin

    def draw_block(d, fill_main, fill_sub):
        cx, cy, r = x0 + logo // 2, y0 + block_h // 2, logo // 2
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=fill_main, width=max(2, unit // 8))
        r2 = int(r * 0.45)
        d.polygon([(cx, cy - r2), (cx + r2, cy), (cx, cy + r2), (cx - r2, cy)], fill=fill_main)
        tx = x0 + logo + gap
        d.text((tx, y0 - tb[1]), title, font=title_font, fill=fill_main)
        d.text((tx, y0 + (tb[3] - tb[1]) + int(unit * 0.35) - sb[1]), line2, font=small_font, fill=fill_sub)

    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_block(ImageDraw.Draw(shadow), (0, 0, 0, 150), (0, 0, 0, 150))
    shadow = shadow.filter(ImageFilter.GaussianBlur(max(2, unit // 6)))
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_block(ImageDraw.Draw(overlay), (255, 255, 255, 175), (255, 255, 255, 150))
    out = Image.alpha_composite(Image.alpha_composite(img, shadow), overlay)
    return out.convert("RGB")


def slug(filename: str) -> str:
    stem = Path(filename).stem
    return (
        stem.lower()
            .replace(" ", "-")
            .replace("_", "-")
    )


def write_stub_frontmatter(output_dir: Path, title: str) -> None:
    index = output_dir / "index.md"
    if index.exists():
        return  # don't overwrite manual edits
    index.write_text(
        textwrap.dedent(f"""\
            ---
            title: "{title}"
            date: ""
            location: ""
            species: ""
            camera: ""
            lens: ""
            settings: ""
            caption: ""
            categories: []
            draft: false
            ---

            <!-- Add your story / observation notes here -->
        """),
        encoding="utf-8",
    )


def process(input_path: Path, gallery_dir: Path) -> None:
    name = slug(input_path.name)
    output_dir = gallery_dir / name
    output_dir.mkdir(parents=True, exist_ok=True)

    cover_path = output_dir / "cover.webp"

    with Image.open(input_path) as img:
        # Preserve EXIF orientation
        try:
            from PIL import ImageOps
            img = ImageOps.exif_transpose(img)
        except Exception:
            pass

        watermarked = add_watermark(img, WATERMARK_TEXT)
        # exif=b"" explicitly strips all EXIF/GPS metadata from the saved file
        watermarked.save(cover_path, "WEBP", quality=WEBP_QUALITY, method=6, exif=b"")

    title = input_path.stem.replace("-", " ").replace("_", " ").title()
    write_stub_frontmatter(output_dir, title)

    print(f"  ✓  {input_path.name}  →  {cover_path}")


def main() -> None:
    if not INPUT_DIR.exists():
        print(f"[error] Input folder '{INPUT_DIR}' not found.")
        print("        Create it and place your RAW/high-res photos inside.")
        sys.exit(1)

    images = [p for p in INPUT_DIR.iterdir() if p.suffix.lower() in SUPPORTED]
    if not images:
        print(f"[warn]  No supported images found in '{INPUT_DIR}'.")
        sys.exit(0)

    GALLERY_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Processing {len(images)} image(s)…\n")

    errors = []
    for img_path in sorted(images):
        try:
            process(img_path, GALLERY_DIR)
        except Exception as exc:
            errors.append((img_path.name, exc))
            print(f"  ✗  {img_path.name}  →  ERROR: {exc}")

    print(f"\nDone. {len(images) - len(errors)} succeeded, {len(errors)} failed.")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
