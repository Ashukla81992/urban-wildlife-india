#!/usr/bin/env python3
"""
curate_gallery.py — rewrite gallery front matter from the curation lists.

Inputs
  data/curation/site_review.txt   one line per reviewed photo already in content/gallery:
                                   slug|CODE|scene        keep, identified as CODE
                                   slug|FIX:CODE|scene    keep, re-identified
                                   slug|BURST[:CODE]|...  near-duplicate of a better frame -> hidden
                                   slug|SKIP / DUP / LOW  not wildlife, exact duplicate, or unusable -> hidden
  data/curation/album_picks.txt    A<index>|CODE|scene for photos imported from the shared albums
  scripts/species_data.py          species names, groups, colours and notes

Hidden photos are only set to draft: true (curated: hidden), nothing is deleted.

Usage:  python3 scripts/curate_gallery.py
"""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from species_data import S, NAME_TO_CODE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "content" / "gallery"
MOMENTS = ROOT / "content" / "moments"
CURATION = ROOT / "data" / "curation"
IST = timezone(timedelta(hours=5, minutes=30))

ALBUM_PLACES = {
    "Benarghatta": ("Bannerghatta Biological Park, Bengaluru", "Bengaluru"),
    "Kannamangala Lake": ("Kannamangala Lake, Bengaluru", "Bengaluru"),
    "Animals and me": ("India", "India"),
    "Wildlife photography": ("India", "India"),
    "Single shares": ("India", "India"),
}
HIMALAYAN = {"BLUETAIL", "MONAL", "YBB", "WHITEWAG", "MALLARD"}

OPENERS = [
    "I found this {name} {scene}.",
    "A quiet moment with a {name} {scene}.",
    "This {name} was {scene} when I raised the camera.",
    "I spent a while watching this {name} {scene}.",
    "Sometimes the best encounters are the unplanned ones: a {name} {scene}.",
]
OPENERS_PLAIN = [
    "I found this {name} going about its day, unbothered by the city around it.",
    "A quiet moment with a {name}.",
    "I spent a while watching this {name} before taking a single frame.",
    "This {name} let me watch for a few minutes from a respectful distance.",
]
CARE = [
    "I kept my distance, used a long lens and moved on before it showed any sign of stress.",
    "No baiting, no calls and no flash: just patience, and leaving the animal exactly as I found it.",
    "Wildlife comes first; if a subject changes its behaviour because of me, I have come too close.",
    "I share this frame to remind us how much life still lives alongside us, and how much it depends on our care.",
    "If you meet this animal, enjoy it quietly and give it space. That is the whole secret.",
]
CARE_CAPTIVE = [
    "This animal lives in managed care, so I photographed it from the public viewing area without tapping glass or calling for attention.",
    "Zoo animals are ambassadors for their wild relatives; I hope this picture makes someone care about the forests they come from.",
]
GROUP_NOTES = {
    "Birds": [
        "Watch the eye and the posture: a relaxed bird preens, feeds and ignores you, and that is the moment worth waiting for.",
        "Birds are the easiest wildlife to notice in a city, and each one tells you something about the trees, water and insects around it.",
        "Early mornings are best: the light is soft, the birds are busiest and the streets are still quiet.",
    ],
    "Mammals": [
        "Mammals in the city live in the gaps we leave them: old trees, empty plots, lake edges and the kindness of neighbours.",
        "I try to photograph animals at their own eye level, which is often the only way to see the world the way they do.",
    ],
    "Reptiles": [
        "Reptiles need the sun to warm up, so sunny walls, kerbs and logs are the best places to look for them.",
        "Most reptiles are shy and harmless, and they are far more afraid of us than we are of them.",
    ],
    "Amphibians": ["Amphibians need clean water and damp shelter, two things that are vanishing fast from our cities."],
    "Insects & Spiders": [
        "Small creatures run the world: they pollinate our food, recycle waste and feed almost every bird you see.",
        "A macro lens turns a balcony or a garden bed into a whole new world of colour and detail.",
    ],
    "Fish": ["What happens under the surface decides what we see above it."],
    "Plants & Fungi": ["Native plants are the foundation of urban wildlife; every butterfly and sunbird starts with them."],
    "Sky & Landscapes": ["Habitat is everything: protect the place and the wildlife usually follows."],
}

CAPTIVE = {"ZEBRA", "GIRAFFE", "HIPPO", "BABOON", "OSTRICH", "EMU"}


def pick(options, key):
    h = int(hashlib.md5(key.encode()).hexdigest(), 16)
    return options[h % len(options)]


def article_fix(text):
    return re.sub(r"\ba ([AEIOU])", r"an \1", text)


def scene_phrase(scene):
    s = scene.strip()
    if not s:
        return ""
    # "on a wire" / "in flight" read naturally after the name; bare nouns need a joiner
    if re.match(r"^(on|in|at|by|with|among|against|beside|from|during|under|near|after|as|"
                r"preening|resting|feeding|hunting|foraging|swimming|wading|taking|drying|"
                r"skimming|basking|snacking|sharing|staring|peeking|dropping|surfacing|"
                r"crossing|gathering|splashing|cooling|browsing|landing|lounging|making|"
                r"greeting|holding|carrying|rescuing|caring|meeting)\b", s):
        return s
    return "— " + s


def make_title(code, scene):
    name = S[code]["name"]
    if not scene:
        return name
    t = f"{name} {scene_phrase(scene)}".replace(" — ", ", ")
    return t[0].upper() + t[1:]


def place_for(code, location):
    if location and location != "India":
        return location
    if code in HIMALAYAN:
        return "Western Himalaya, India"
    return "India"


def story(code, scene, slug, location, date):
    sp = S[code]
    name = sp["name"]
    lines = []
    if scene and scene_phrase(scene).startswith("— "):
        lines.append(article_fix(f"{scene[0].upper() + scene[1:]}: a {name}, photographed as I found it."))
    elif scene:
        lines.append(article_fix(pick(OPENERS, slug).format(name=name, scene=scene)))
    else:
        lines.append(article_fix(pick(OPENERS_PLAIN, slug).format(name=name)))
    if sp["about"]:
        lines.append(sp["about"])
    notes = GROUP_NOTES.get(sp["group"])
    if notes:
        lines.append(pick(notes, slug + "note"))
    if location and location != "India":
        where = ("at " if any(k in location for k in ("Lake", "Park")) else "in ") + location
    else:
        where = "in India"
    if date:
        lines.append(f"Photographed {where}, {date.strftime('%B %Y')}.")
    else:
        lines.append(f"Photographed {where}.")
    lines.append(pick(CARE_CAPTIVE if (code in CAPTIVE or "Biological Park" in (location or "")) else CARE, slug + "care"))
    return "\n\n".join(lines)


def short_caption(code, scene):
    sp = S[code]
    sci = f" ({sp['sci']})" if sp["sci"] else ""
    base = f"{sp['name']}{sci}"
    return f"{base}, {scene}." if scene else f"{base}."


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def yaml_list(xs):
    return "[" + ", ".join(yaml_str(x) for x in xs) + "]"


def read_front(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, m.group(2)


def _read_map(name):
    f = CURATION / name
    if not f.exists():
        return {}
    out = {}
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            k, _, v = line.partition("|")
            out[k.strip()] = v.strip()
    return out


TITLES = _read_map("titles.txt")        # slug -> witty display title
HIDDEN = set(_read_map("hidden.txt"))   # extra slugs to hide
FEATURED = list(_read_map("featured.txt"))  # slideshow order; first = spotlight
STORIES = CURATION / "stories"          # optional hand-written story: stories/<slug>.md


def write_bundle(path, *, code, scene, slug, date, location, camera="", lens="", settings="", draft=False, extra=None, old_title=""):
    sp = S[code]
    title = TITLES.get(slug) or make_title(code, scene)
    draft = draft or slug in HIDDEN
    if extra is None and slug in HIDDEN:
        extra = {"curated": "hidden"}
    if slug in FEATURED:
        extra = dict(extra or {}, featured="true", featured_order=str(FEATURED.index(slug) + 1))
        if FEATURED.index(slug) == 0:
            extra["spotlight"] = "true"
    if not scene and old_title and old_title.lower() not in (sp["name"].lower(), "") and code == NAME_TO_CODE.get(old_title.split(" (")[0], code):
        title = old_title
    place = place_for(code, location)
    city = place.split(",")[-1].strip() if "," in place else place
    custom = STORIES / f"{slug}.md"
    body = custom.read_text(encoding="utf-8").strip() if custom.exists() else story(code, scene, slug, place, date)
    desc = re.sub(r"\s+", " ", f"{sp['name']}: {title}. {sp['about'].split('. ')[0] if sp['about'] else ''}").strip()[:158]
    fm = [
        "---",
        f"title: {yaml_str(title)}",
        f"date: {date.strftime('%Y-%m-%d') if date else '2020-01-01'}",
        f"location: {yaml_str(place)}",
        f"species: {yaml_str(sp['name'] + (' (' + sp['sci'] + ')' if sp['sci'] else ''))}",
        f"common_name: {yaml_str(sp['name'])}",
        f"scientific_name: {yaml_str(sp['sci'])}",
        f"camera: {yaml_str(camera)}",
        f"lens: {yaml_str(lens)}",
        f"settings: {yaml_str(settings)}",
        f"caption: {yaml_str(short_caption(code, scene))}",
        f"description: {yaml_str(desc)}",
        f"categories: {yaml_list([sp['group']])}",
        f"animals: {yaml_list([sp['name'].split(' (')[0]])}",
        f"places: {yaml_list([city])}",
        f"colours: {yaml_list(sp['colours'])}",
        f"species_code: {yaml_str(code)}",
    ]
    for k, v in (extra or {}).items():
        fm.append(f"{k}: {v}")
    fm.append(f"draft: {'true' if draft else 'false'}")
    fm.append("---")
    path.write_text("\n".join(fm) + "\n" + body + "\n", encoding="utf-8")


def parse_date(v):
    try:
        return datetime.strptime(v.strip().strip('"')[:10], "%Y-%m-%d")
    except Exception:
        return None


def curate_site():
    review = {}
    for line in (CURATION / "site_review.txt").read_text().splitlines():
        if not line.strip():
            continue
        parts = line.split("|") + ["", ""]
        review[parts[0]] = (parts[1], parts[2])
    stats = {"kept": 0, "hidden": 0}
    for d in sorted(GALLERY.iterdir()):
        idx = d / "index.md"
        if not idx.exists() or d.name.startswith("album-"):
            continue
        fm, _ = read_front(idx)
        tag, scene = review.get(d.name, ("", ""))
        hidden = tag in ("SKIP", "DUP", "LOW", "FIX:SKIP") or tag.startswith("BURST")
        if tag.startswith("FIX:"):
            code = tag[4:]
        elif tag.startswith("BURST:"):
            code = tag[6:]
        elif tag and tag not in ("SKIP", "DUP", "LOW", "BURST"):
            code = tag
        else:
            name = fm.get("species", "").strip('"').split(" (")[0]
            code = NAME_TO_CODE.get(name)
        if hidden and (not code or code not in S):
            # keep the old file but hide it
            text = idx.read_text(encoding="utf-8")
            text = re.sub(r"^draft: .*$", "draft: true", text, flags=re.M)
            if "curated:" not in text:
                text = text.replace("\ndraft: true", "\ncurated: hidden\ndraft: true", 1)
            idx.write_text(text, encoding="utf-8")
            stats["hidden"] += 1
            continue
        if not code or code not in S:
            print("no species for", d.name, fm.get("species"))
            continue
        write_bundle(idx, code=code, scene=scene, slug=d.name, date=parse_date(fm.get("date", "")),
                     location=fm.get("location", "").strip('"') or "India",
                     camera=fm.get("camera", "").strip('"'), lens=fm.get("lens", "").strip('"'),
                     settings=fm.get("settings", "").strip('"'), draft=hidden,
                     old_title="",
                     extra={"curated": "hidden"} if hidden else None)
        stats["hidden" if hidden else "kept"] += 1
    return stats


def curate_albums():
    picks = json.loads((CURATION / "album_items.json").read_text())
    n = 0
    for line in (CURATION / "album_picks.txt").read_text().splitlines():
        if not line.strip():
            continue
        aid, code, scene = (line.split("|") + ["", ""])[:3]
        item = picks[aid[1:]]
        place = ALBUM_PLACES[item["album"]][0]
        date = datetime.fromtimestamp(item["ts"] / 1000, IST) if item.get("ts") else None
        if code == "ME":
            d = MOMENTS / f"moment-{aid[1:]}"
            if not (d / "cover.webp").exists():
                continue
            plain = "Me " + scene if scene else "Animals and me"
            plain = plain[0].upper() + plain[1:]
            title = TITLES.get(d.name, plain)
            (d / "index.md").write_text(
                "---\n"
                f"title: {yaml_str(title)}\n"
                f"date: {date.strftime('%Y-%m-%d') if date else '2020-01-01'}\n"
                f"caption: {yaml_str(plain + '.')}\n"
                f"draft: {'true' if d.name in HIDDEN else 'false'}\n---\n", encoding="utf-8")
            n += 1
            continue
        slug = f"album-{aid[1:]}"
        d = GALLERY / slug
        if not (d / "cover.webp").exists():
            continue
        write_bundle(d / "index.md", code=code, scene=scene, slug=slug, date=date, location=place,
                     extra={"source_album": yaml_str(item["album"])})
        n += 1
    return n


if __name__ == "__main__":
    print("site:", curate_site())
    print("albums:", curate_albums())
