#!/usr/bin/env python3
"""
import_albums.py — bring the photos picked from the shared Google Photos albums into the site.

Reads data/curation/album_items.json (index -> image URL, album, timestamp) and
data/curation/album_picks.txt (which items to keep), downloads each picked photo at
2400 px on the long edge (the original full-resolution file never leaves Google Photos),
burns in the signature watermark, strips metadata and saves a WebP page bundle:

    content/gallery/album-<index>/cover.webp      wildlife photos
    content/moments/moment-<index>/cover.webp     "Animals & me" photos

Then run scripts/curate_gallery.py to write the captions.
Note: the committed album_items.json keeps only album, timestamp and size. The image
links are private to the shared albums and expire, so they are not committed: add a
"url" to each item (from the album page) before running this script again.
"""
import io
import json
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageOps

sys.path.insert(0, str(Path(__file__).parent))
from watermark import add_watermark  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CUR = ROOT / "data" / "curation"


def main():
    items = json.loads((CUR / "album_items.json").read_text())
    for line in (CUR / "album_picks.txt").read_text().splitlines():
        if not line.strip():
            continue
        aid, code = line.split("|")[:2]
        key = aid[1:]
        out_dir = ROOT / "content" / ("moments" if code == "ME" else "gallery") / (f"moment-{key}" if code == "ME" else f"album-{key}")
        cover = out_dir / "cover.webp"
        if cover.exists():
            continue
        item = items[key]
        data = urllib.request.urlopen(item["url"] + "=w2400-h2400", timeout=60).read()
        img = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
        year = datetime.fromtimestamp(item["ts"] / 1000).year if item.get("ts") else None
        out_dir.mkdir(parents=True, exist_ok=True)
        add_watermark(img, year=year).save(cover, "WEBP", quality=84, method=6, exif=b"")
        print("  ✓", aid, "→", cover.relative_to(ROOT))


if __name__ == "__main__":
    main()
