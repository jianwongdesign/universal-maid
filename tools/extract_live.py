"""Extract the main content of each saved live page into content/pages.json.

Usage: python tools/extract_live.py <dir-with-saved-html> <urls.txt>
Keeps headings, paragraphs, lists, images and tables in document order.
Drops scripts, forms, sliders and any injected spam (the live site is hacked).
"""
import json, re, sys, pathlib
from bs4 import BeautifulSoup, NavigableString

SPAM = re.compile(r"spieler|anbieter|sicherstellt|casino|gamstop|fortune tiger|slot|bet(ting)?\b|wett|spielothek|bonus ohne|poker|roulette|jackpot|\b777\b", re.I)
SKIP_TAGS = {"script", "style", "noscript", "form", "iframe", "svg", "button", "select", "input", "textarea"}
BLOCK = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "ul", "ol", "img", "table", "blockquote"}


def clean(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    return t


def text_of(el):
    return clean(el.get_text(" "))


INLINE_OK = {"a", "strong", "b", "em", "i", "br"}


def inline_html(el, top=True):
    """Text with only safe inline tags kept (a/strong/em/br)."""
    parts = []
    for ch in el.children:
        if isinstance(ch, NavigableString):
            parts.append(html_escape(str(ch)))
        elif ch.name in SKIP_TAGS or ch.name == "img":
            continue
        elif ch.name in INLINE_OK:
            inner = inline_html(ch, False)
            if ch.name == "br":
                parts.append("<br>")
            elif ch.name == "a" and ch.get("href"):
                parts.append('<a href="%s">%s</a>' % (html_escape(ch["href"], True), inner))
            elif ch.name in ("strong", "b"):
                parts.append("<strong>%s</strong>" % inner if inner.strip() else inner)
            elif ch.name in ("em", "i"):
                parts.append("<em>%s</em>" % inner if inner.strip() else inner)
            else:
                parts.append(inner)
        else:
            parts.append(inline_html(ch, False))
    out = re.sub(r"\s+", " ", "".join(parts))
    return out.strip() if top else out


def html_escape(s, quote=False):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;") if quote else s


def walk(node, out, seen_imgs):
    for ch in node.children:
        if isinstance(ch, NavigableString) or not getattr(ch, "name", None):
            continue
        n = ch.name
        if n in SKIP_TAGS:
            if n == "form":
                out.append({"t": "form"})
            continue
        cls = " ".join(ch.get("class", []))
        if re.search(r"sharedaddy|jp-relatedposts|comments|wpcf7|rev_slider|navigation|breadcrumb", cls):
            if "wpcf7" in cls:
                out.append({"t": "form"})
            continue
        if n in ("h1", "h2", "h3", "h4", "h5", "h6"):
            t = text_of(ch)
            if t:
                out.append({"t": "h", "lvl": int(n[1]), "text": t})
        elif n == "p":
            imgs = ch.find_all("img")
            for im in imgs:
                add_img(im, out, seen_imgs)
            t = text_of(ch)
            if t:
                out.append({"t": "p", "text": t, "html": inline_html(ch)})
        elif n in ("ul", "ol"):
            lis = [li for li in ch.find_all("li", recursive=False) if text_of(li)]
            items = [text_of(li) for li in lis]
            html_items = [inline_html(li) for li in lis]
            if items:
                out.append({"t": "list", "ordered": n == "ol", "items": items, "html": html_items})
        elif n == "img":
            add_img(ch, out, seen_imgs)
        elif n == "table":
            rows = []
            for tr in ch.find_all("tr"):
                cells = [text_of(c) for c in tr.find_all(["td", "th"])]
                if any(cells):
                    rows.append(cells)
            if rows:
                out.append({"t": "table", "rows": rows})
        elif n == "blockquote":
            t = text_of(ch)
            if t:
                out.append({"t": "quote", "text": t})
        else:
            # leaf div with only text?
            if not ch.find(list(BLOCK) + ["div", "section"]):
                t = text_of(ch)
                if t and len(t) > 2:
                    out.append({"t": "p", "text": t})
            else:
                walk(ch, out, seen_imgs)


def add_img(im, out, seen):
    src = im.get("data-lazy-src") or im.get("data-src") or im.get("src") or ""
    if src.startswith("//"):
        src = "https:" + src
    if not src or src.startswith("data:") or src in seen:
        return
    if re.search(r"logo|icon|spinner|loader|gravatar|emoji", src, re.I):
        return
    seen.add(src)
    out.append({"t": "img", "src": src, "alt": clean(im.get("alt", "")), "w": im.get("width"), "h": im.get("height")})


def main(d, urls):
    d = pathlib.Path(d)
    pages = []
    for u in pathlib.Path(urls).read_text().split():
        p = u.replace("https://www.unitedchannel.com.sg/", "").strip("/")
        f = d / ((p.replace("/", "__") or "home") + ".html")
        soup = BeautifulSoup(f.read_text(errors="ignore"), "lxml")
        title = clean(soup.title.get_text()) if soup.title else p
        desc = soup.find("meta", attrs={"name": "description"})
        root = soup.find(id="content") or soup.find("article") or soup.body
        art = root.find("article") or root
        for bad in art.find_all(class_=re.compile(r"entry-meta|page-header|entry-footer")):
            bad.decompose()
        blocks = []
        walk(art, blocks, set())
        blocks = [b for b in blocks if not SPAM.search(json.dumps(b))]
        # drop WordPress byline/date leftovers
        blocks = [b for b in blocks if not (b["t"] == "p" and (b["text"] == "United Channel" or re.fullmatch(r"\d{4}-\d\d-\d\dT[\d:+-]+", b["text"])))]
        # drop exact duplicate consecutive text blocks
        dedup = []
        for b in blocks:
            if dedup and b == dedup[-1]:
                continue
            dedup.append(b)
        pages.append({"path": p, "title": title, "desc": desc.get("content") if desc else "", "blocks": dedup})
    json.dump(pages, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
