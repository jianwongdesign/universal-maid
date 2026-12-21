"""Trim white padding baked into the live site's images: letterbox bars on the 300x300
WordPress thumbnails, and the big white canvas around the 500x500 client logos.

The old gallery thumbnails pad landscape/portrait photos to a square with white
bars. In the new grids those bars show as uneven white gaps, so we crop them off
and record the new size in content/images.json. Safe to rerun: already-trimmed
files have no bars left and are skipped.
"""
import json
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DB = ROOT / "content/images.json"


def bars_bbox(im):
    """Content box if the image has white bars on two opposite sides, else None."""
    rgb = im.convert("RGB")
    diff = ImageChops.difference(rgb, Image.new("RGB", rgb.size, (255, 255, 255)))
    bb = diff.convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if not bb:
        return None
    W, H = rgb.size
    x0, y0, x1, y1 = bb
    full_w, full_h = x0 == 0 and x1 == W, y0 == 0 and y1 == H
    if full_w and not full_h and y0 >= 8 and H - y1 >= 8:
        return (0, y0 + 1, W, y1 - 1)   # bars top and bottom (1px inset drops the soft edge)
    if full_h and not full_w and x0 >= 8 and W - x1 >= 8:
        return (x0 + 1, 0, x1 - 1, H)   # bars left and right
    return None


def logo_bbox(rgb):
    """Client logos sit small on a big white square: crop to the artwork plus a little air."""
    diff = ImageChops.difference(rgb, Image.new("RGB", rgb.size, (255, 255, 255)))
    bb = diff.convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if not bb:
        return None
    W, H = rgb.size
    x0, y0, x1, y1 = bb
    if (x1 - x0) * (y1 - y0) > 0.6 * W * H:
        return None
    pad = max(4, round(0.06 * max(x1 - x0, y1 - y0)))
    return (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))


def main():
    db = json.loads(DB.read_text())
    done = 0
    for url, im in db.items():
        if (im["w"], im["h"]) != (300, 300):
            continue
        f = SITE / im["src"]
        img = Image.open(f)
        box = bars_bbox(img)
        if not box:
            continue
        out = img.convert("RGB").crop(box)
        out.save(f, "WEBP", quality=90, method=6)
        im["w"], im["h"] = out.size
        im["trimmed"] = "white letterbox bars removed"
        done += 1
    for url, im in db.items():
        if (im["w"], im["h"]) != (500, 500):
            continue
        f = SITE / im["src"]
        img = Image.open(f).convert("RGB")
        box = logo_bbox(img)
        if not box:
            continue
        img.crop(box).save(f, "WEBP", quality=92, method=6)
        im["w"], im["h"] = box[2] - box[0], box[3] - box[1]
        im["logo"] = True
        im["trimmed"] = "white canvas around the logo removed"
        done += 1
    DB.write_text(json.dumps(db, indent=1, ensure_ascii=False))
    print(f"trimmed {done} images")


if __name__ == "__main__":
    main()
