# Urban Wildlife India

> A high-performance, dark-mode wildlife photography gallery — built with Hugo, deployed free on GitHub Pages.

**Live site →** [ashukla81992.github.io/urban-wildlife-india](https://ashukla81992.github.io/urban-wildlife-india/)

---

## What this is

A curated gallery of original urban wildlife photography from across India — leopards in Mumbai, owls on wires, macaques in palm fronds. Built to be fast, beautiful, and as theft-resistant as a static site can be.

**Tech stack:** Hugo (extended) · GitHub Pages · GitHub Actions · Pillow (Python)

---

## Features

| Feature | Detail |
|---|---|
| Dark, photo-first UI | Hero slideshow, stats, "explore by group" and "explore by colour" |
| Bento gallery | CSS grid; wide photos span two columns, tall photos two rows |
| Filter bar | Search, animal group, colour (multi-select), place and sort; state kept in the URL (`#group=birds&colour=grey`) |
| Built-in lightbox | Keyboard, swipe, caption panel and a link to the full story |
| Browse pages | Species (`/animals/`), Places (`/places/`), Colours (`/colours/`), Groups (`/categories/`), Animals & Me (`/moments/`) |
| Per-photo pages | Story, species, tags, "more of this species" |
| Image protection | CSS `background-image` + transparent shield · no right-click/drag/long-press · blocked save/print/DevTools keys · page veiled on Print Screen or when the window loses focus · printing disabled · tiled on-screen watermark |
| Signature watermark | `watermark.py` burns the logo, name and © line into the pixels |
| EXIF stripped | GPS & metadata removed on export |
| WebP output | Hugo image processing + Pillow both output WebP |
| Auto-deploy | GitHub Actions builds & deploys on every push to `main` |

---

## Quick start

### Prerequisites

| Tool | Version |
|---|---|
| [Hugo (extended)](https://gohugo.io/installation/) | ≥ 0.157 |
| Python | ≥ 3.10 |
| Pillow | `pip install Pillow` |

### 1. Clone & preview

```bash
git clone https://github.com/Ashukla81992/urban-wildlife-india.git
cd urban-wildlife-india
hugo server --buildDrafts
```

Open **http://localhost:1313**

---

## Adding new photos

### Step 1 — Drop originals into `raw_photos/`

```
raw_photos/
    kingfisher-dive.jpg
    spotted-deer-roadside.png
    ...
```

This folder is `.gitignored` — your high-res originals never leave your disk.

### Step 2 — Run the watermark script

```bash
# Activate your shared Python venv
source ~/Personal\ Repos/ContentVideoGenrator/activate_shared_venv.sh

# Process all images in raw_photos/
python3 scripts/watermark.py
```

For each image this creates a **page bundle** under `content/gallery/<slug>/`:

```
content/gallery/kingfisher-dive/
    cover.webp      ← watermarked, EXIF-stripped, 85% quality WebP
    index.md        ← stub front matter — fill this in
```

### Step 3 — Fill in the metadata

Open the generated `index.md` and complete the front matter:

```yaml
---
title: "Kingfisher Mid-Dive"
date: 2025-09-14
location: "Powai Lake, Mumbai"
species: "Common Kingfisher (Alcedo atthis)"
camera: "Sony A7 IV"
lens: "200–600mm f/5.6–6.3 G"
settings: "1/2000s · f/6.3 · ISO 1600"
caption: "A male kingfisher hits the water at 40 km/h."
common_name: "Common Kingfisher"
scientific_name: "Alcedo atthis"
categories: ["Birds"]                 # animal group (one of species_data.GROUPS)
animals: ["Common Kingfisher"]        # species page
places: ["Mumbai"]                    # place page
colours: ["blue", "orange"]           # colour filter: black white grey brown orange yellow green blue red pink purple
description: "SEO meta description here (150–160 chars)."
draft: false
---

Story / observation notes go here as Markdown.
```

### Step 4 — Preview, then push

```bash
hugo server --buildDrafts   # verify locally

git add content/gallery/kingfisher-dive/
git commit -m "Add: Kingfisher mid-dive, Powai Lake"
git push
```

GitHub Actions builds and deploys automatically — live in ~2 minutes.

---

## Site editor (owner only)

Open **/admin/** on the live site to change any photo's title, species, place, colours, story, visibility, slideshow position or Spotlight. Sign in with a GitHub fine-grained token for this repository with *Contents: read and write*; each save is a commit to `main`, and the site redeploys a few minutes later. Anyone can open the page, but without a token that can write to the repository nothing can be saved. The token stays in your browser.

After editing online, don't re-run `scripts/curate_gallery.py`: it rewrites every photo from the files in `data/curation/` and would undo those edits.

## Curation scripts

| Script | What it does |
|---|---|
| `scripts/species_data.py` | Species list: name, scientific name, group, colours and a short note, keyed by a code (e.g. `CK` = Common Kingfisher) |
| `scripts/curate_gallery.py` | Reads the review files in `data/curation/` and rewrites every photo's front matter and caption; photos judged duplicates or weak get `draft: true` (nothing is deleted) |
| `scripts/import_albums.py` | Downloads the picked Google Photos album images, adds the signature watermark and creates page bundles |

`data/curation/site_review.txt` holds one line per site photo: `slug|CODE|note` (or `SKIP`, `DUP`, `LOW`, `BURST`).
`data/curation/titles.txt` (`slug|title`) holds the witty display titles; `hidden.txt` lists extra slugs to hide; `featured.txt` sets the slideshow order (the first one is the Spotlight); `stories/<slug>.md` replaces the generated story for one photo.
`data/curation/album_picks.txt` holds the chosen album photos as `A<index>|CODE|note`; `CODE` `ME` puts the photo in *Animals & Me*.

---

## Project structure

```
.
├── .github/
│   └── workflows/hugo.yml        ← CI/CD: build + deploy on push to main
│
├── content/
│   ├── gallery/                  ← one page bundle per photo
│   │   └── <slug>/
│   │       ├── index.md          ← front matter + story
│   │       └── cover.webp        ← generated by watermark.py
│   └── about.md
│
├── layouts/
│   ├── _default/
│   │   ├── baseof.html           ← HTML shell, fonts, JS/CSS links
│   │   ├── single.html           ← generic page
│   │   ├── taxonomy.html         ← category list page
│   │   └── term.html             ← single category page
│   ├── gallery/
│   │   ├── list.html             ← bento grid with filter bar
│   │   └── single.html           ← full-bleed photo + metadata
│   ├── index.html                ← homepage (hero + featured grid)
│   └── partials/
│       ├── header.html
│       ├── footer.html
│       ├── gallery-card.html     ← tile with shield overlay
│       ├── filters.html          ← search / group / colour / place filters
│       └── lightbox.html
│
├── raw_photos/                   ← .gitignored — originals go here
│
├── scripts/
│   ├── watermark.py              ← batch watermark + WebP converter
│   ├── species_data.py
│   ├── curate_gallery.py
│   └── import_albums.py
│
├── static/
│   ├── css/main.css              ← dark theme, bento grid, lightbox, responsive
│   └── js/
│       ├── gallery.js            ← lazy loading, filters, lightbox, slideshow, nav
│       └── shield.js             ← copy / screenshot deterrents
│
└── hugo.toml                     ← site config
```

---

## Deploying to GitHub Pages

### First time

1. Push to GitHub:
```bash
git remote add origin https://github.com/Ashukla81992/urban-wildlife-india.git
git push -u origin main
```

2. In your GitHub repo go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**.

The workflow handles everything else — no manual build step needed.

### Every update after that

```bash
git add .
git commit -m "Add: <description>"
git push
```

---

## Image protection layers

No browser-side protection is absolute, but these layers stop the vast majority of casual copying:

| Layer | How it works |
|---|---|
| **CSS `background-image`** | Right-clicking a gallery tile shows no "Save Image As" — the image URL is in CSS, not in an `<img>` tag |
| **Transparent shield div** | A `position:absolute` div sits above the background, so any right-click hits the div, not the image |
| **`shield.js`** | Blocks context menu on gallery surfaces; blocks `Ctrl/Cmd+S`, `F12`, DevTools keyboard shortcuts |
| **Privacy veil** | The page blurs and is covered when the window loses focus, on Print Screen and when printing |
| **Tiled watermark** | The lightbox and photo pages lay a faint repeating © mark over the photo |
| **Watermark in pixel data** | `watermark.py` burns your handle into the image before it ever reaches the server — survives any download |
| **EXIF stripped** | No GPS location or camera metadata in published files (`exif=b""` in Pillow) |
| **Medium-res lightbox** | The lightbox opens an 1800px version, not the master |

Screenshots cannot be fully blocked by any website; these layers deter them and the burned-in signature travels with any copy.

---

## Configuration

Edit `hugo.toml` to customise:

```toml
title  = "Urban Wildlife India"          # site title

[params]
  description = "..."                    # meta description
  author      = "@urbanwildlifeindia"    # shown in footer
  watermark   = "@urbanwildlifeindia"    # burned into images
```

Edit `scripts/watermark.py` to change:

```python
WATERMARK_TEXT = "@urbanwildlifeindia"   # your handle
WEBP_QUALITY   = 85                      # 1–100
FONT_RATIO     = 1 / 35                  # watermark size relative to image width
```

---

## License

All photographs © Urban Wildlife India. All rights reserved.  
Code: MIT — free to use, adapt, and deploy for your own gallery.
