"""Social share cards + Open Graph / Twitter tags for every built page.

Run after build_pages.py. For each site/**/index.html (redirect pages skipped) it:
  * renders a 1200x630 card (site/assets/og/<slug>.jpg): brand panel with logo, the page's
    h1 and phone number on the left, the page's hero photo on the right;
  * writes og:* and twitter:* tags (plus canonical) into <head>, between OG markers, so it
    can be rerun safely.

SITE_URL is the address the pages are shared from. Change it to the live domain at launch
(OG URLs must be absolute).
"""
import html
import pathlib
import re
import sys
import textwrap

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OG_DIR = SITE / "assets" / "og"
SITE_URL = "https://jianwongdesign.github.io/universal-maid/"
SITE_NAME = "United Channel Employment Agency"
W, H = 1200, 630
BLUE, BLUE_DARK, SUN, WHITE, INK = "#4766B2", "#36539A", "#FFD43B", "#FFFFFF", "#1F2733"
CACHE = ROOT / "tools" / ".fontcache"


def font(weight, size):
    CACHE.mkdir(exist_ok=True)
    ttf = CACHE / f"Figtree-{weight}.ttf"
    if not ttf.exists():   # Pillow can't read woff2: decompress once with fontTools
        f = TTFont(SITE / "assets" / "fonts" / f"Figtree-{weight}.woff2")
        f.flavor = None
        f.save(ttf)
    return ImageFont.truetype(str(ttf), size)


FOCUS = {"uc-cleaning": (1.0, 0.5)}   # hero photos with ad text on one side: crop to the other


def cover(img, w, h, focus=(0.5, 0.42)):
    return ImageOps.fit(img.convert("RGB"), (w, h), Image.LANCZOS, centering=focus)


def rounded(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, *img.size), r, fill=255)
    return img, m


def wrap_title(d, text, max_w, sizes=(64, 58, 52, 46, 40)):
    for s in sizes:
        f = font(800, s)
        for width in range(30, 8, -1):
            lines = textwrap.wrap(text, width)
            if len(lines) <= 3 and all(d.textlength(l, font=f) <= max_w for l in lines):
                return f, lines, s
    f = font(800, sizes[-1])
    lines = textwrap.wrap(text, 22)[:3]
    lines[-1] = lines[-1].rstrip(".,") + "…"
    return f, lines, sizes[-1]


def card(title, photo_path, out, kicker, focus=(0.5, 0.42)):
    im = Image.new("RGB", (W, H), BLUE)
    d = ImageDraw.Draw(im)
    # photo panel, right
    px, py, pw, ph = 640, 40, 520, 550
    if photo_path and photo_path.exists():
        p, m = rounded(cover(Image.open(photo_path), pw, ph, focus), 28)
        im.paste(p, (px, py), m)
    else:
        d.rounded_rectangle((px, py, px + pw, py + ph), 28, fill=BLUE_DARK)
    # logo in a white chip
    logo = Image.open(SITE / "assets" / "img" / "logo.png").convert("RGBA")
    logo.thumbnail((112, 82), Image.LANCZOS)
    d.rounded_rectangle((60, 52, 60 + 150, 52 + 108), 22, fill=WHITE)
    im.paste(logo, (60 + (150 - logo.width) // 2, 52 + (108 - logo.height) // 2), logo)
    # kicker + title
    d.text((60, 196), kicker.upper(), font=font(700, 22), fill="#D6E2F7")
    f, lines, s = wrap_title(d, title, 540)
    y = 236
    for l in lines:
        d.text((60, y), l, font=f, fill=WHITE)
        y += int(s * 1.12)
    # phone pill
    fp = font(800, 30)
    label = "Call 6344 8807"
    tw = d.textlength(label, font=fp)
    d.rounded_rectangle((60, 500, 60 + tw + 56, 500 + 66), 33, fill=SUN)
    d.text((60 + 28, 500 + 15), label, font=fp, fill=INK)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "JPEG", quality=86, optimize=True, progressive=True)


def text_of(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def main():
    done = 0
    for f in sorted(SITE.rglob("index.html")):
        t = f.read_text()
        if 'http-equiv="refresh"' in t:
            continue
        rel = f.parent.relative_to(SITE).as_posix()
        rel = "" if rel == "." else rel
        slug = rel.replace("/", "-") or "home"
        url = SITE_URL + (rel + "/" if rel else "")
        title = text_of(re.search(r"<title>(.*?)</title>", t, re.S).group(1))
        desc_m = re.search(r'<meta name="description" content="([^"]*)"', t)
        desc = html.unescape(desc_m.group(1)) if desc_m else ""
        h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        h1 = text_of(h1_m.group(1)) if h1_m else title.split(" | ")[0]
        # hero photo: first image in the page hero (inner pages) or the homepage hero
        hero = re.search(r'class="(?:ph-media|hero-media|hero-grid)".*?<img src="([^"]+)"', t, re.S) \
            or re.search(r'<img src="([^"]+)"[^>]*fetchpriority="high"', t)
        photo = (f.parent / html.unescape(hero.group(1))).resolve() if hero else None
        if rel == "":
            kicker, headline = "Licensed maid agency · Since 2007", "Trusted maids, trained in our own Katong centre"
        else:
            kicker, headline = "United Channel · Singapore", h1
        if rel == "":   # the search title is keyword-stuffed; shares read better plain
            title = "United Channel Employment Agency: Singapore maid agency since 2007"
        img_rel = f"assets/og/{slug}.jpg"
        card(headline, photo, SITE / img_rel, kicker, FOCUS.get(slug, (0.5, 0.42)))
        alt = f"{headline}: United Channel Employment Agency, call 6344 8807"
        tags = "\n".join([
            "<!-- OG -->",
            f'<link rel="canonical" href="{url}">',
            '<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="{SITE_NAME}">',
            '<meta property="og:locale" content="en_SG">',
            f'<meta property="og:title" content="{html.escape(title, True)}">',
            f'<meta property="og:description" content="{html.escape(desc, True)}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{SITE_URL}{img_rel}">',
            '<meta property="og:image:type" content="image/jpeg">',
            f'<meta property="og:image:width" content="{W}">',
            f'<meta property="og:image:height" content="{H}">',
            f'<meta property="og:image:alt" content="{html.escape(alt, True)}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{html.escape(title, True)}">',
            f'<meta name="twitter:description" content="{html.escape(desc, True)}">',
            f'<meta name="twitter:image" content="{SITE_URL}{img_rel}">',
            "<!-- /OG -->",
        ])
        t = re.sub(r"<!-- OG -->.*?<!-- /OG -->\n?", "", t, flags=re.S)
        anchor = re.search(r'<meta name="description"[^>]*>\n', t) or re.search(r"</title>\n", t)
        t = t[:anchor.end()] + tags + "\n" + t[anchor.end():]
        f.write_text(t)
        done += 1
    print("open graph:", done, "pages")


if __name__ == "__main__":
    sys.exit(main())
