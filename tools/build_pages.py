"""Build every inner page of the revamp from content/pages.json.

Usage: python tools/build_pages.py
Writes site/<path>/index.html for each live page path, using the homepage
design (shared assets/css/site.css). The homepage itself (site/index.html)
is hand-built; this script only patches its nav and footer links.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PAGES = {p["path"]: p for p in json.loads((ROOT / "content/pages.json").read_text())}
for _p in PAGES.values():
    for _b in _p["blocks"]:
        if _b["t"] == "p" and "html" not in _b:
            _b["html"] = html.escape(_b["text"])
IMAGES = json.loads((ROOT / "content/images.json").read_text())
LIVE = "https://www.unitedchannel.com.sg/"
E = html.escape

# ---------------------------------------------------------------- site map
GROUPS = [
    ("about", "About us", "about-us", [
        ("about-us", "About Us"), ("training-center", "Training Centre"), ("awards", "Awards"),
        ("achievements", "Achievements"), ("testimonial", "Testimonials"), ("gallery", "Gallery"),
        ("gallery/maids-in-training", "Maids in Training"), ("gallery/deployment", "Deployment"),
        ("facetoface", "Advance Placement Scheme"), ("our-partner", "Our Partner")]),
    ("services", "Maid services", "services", [
        ("services", "All services"), ("recruitments", "Recruitment"), ("new-maid-transfer", "New Maid / Transfer"),
        ("direct-hire-application", "Direct Hire Application"), ("renewal-work-permit", "Renewal of Work Permit"),
        ("cancellation-work-permit", "Cancellation of Work Permit"), ("arrangement-medical-check-up", "Medical Check Up"),
        ("personal-medical-insurance", "Insurance & Security Bond"), ("consultation-counselling", "Consultation & Counselling"),
        ("overseas-local-training", "Overseas & Local Training"), ("housing-services", "Housing Services"),
        ("holiday-drop-off", "Holiday Drop Off"), ("airport-shuttle-service", "Airport Shuttle Service"),
        ("myanmar-maid-promo", "Myanmar Maid Promotion")]),
    ("cleaning", "UC Cleaning", "uc-cleaning", [("uc-cleaning", "UC Cleaning")]),
    ("aircon", "Aircon servicing", "aircon-servicing", [
        ("aircon-servicing", "Aircon Servicing"), ("aircon-servicing/installation", "Installation & Replacement"),
        ("aircon-servicing/maintenance-and-repair", "Maintenance & Repair"),
        ("aircon-servicing/chemical-wash", "Chemical Wash"), ("aircon-servicing/cleaning", "Aircon Cleaning")]),
    ("maids", "Search maid", "search-maid", [
        ("search-maid", "Search Maid"), ("maid-search-1", "Maid Search"), ("fdw-search", "FDW Search"),
        ("maid-profile", "Maid Profile"), ("registration", "Register"), ("login", "Log in")]),
    ("guides", "Guides", "tips-tricks", [
        ("tips-tricks", "All guides"), ("maid-agency", "Why choose United Channel"),
        ("myanmar-maid", "Why choose Myanmar maids"), ("myanmar-maid-in-singapore", "Benefits of Myanmar maids"),
        ("myanmar-maid-singapore", "Choosing a Myanmar maid"), ("myanmar-maids-singapore", "Interviewing Myanmar maids"),
        ("domestic-helper-singapore", "4 questions to ask a helper"), ("domestic-helpers-singapore", "Top 3 countries to hire from"),
        ("domestic-helpers-in-singapore", "Hiring a helper: what to know"), ("maid-agency-in-sg", "Mistakes when hiring an agency"),
        ("common-mistakes-in-choosing-a-maid-agency-in-singapore", "Mistakes when choosing an agency"),
        ("useful-link", "Useful links")]),
    ("help", "Help", "contact-us", [
        ("contact-us", "Contact Us"), ("faq", "FAQ"), ("sitemap", "Sitemap"),
        ("thank-you-for-your-submission", "Thank you"), ("coming-soon", "Coming soon"),
        ("google-adwords-services", "Google AdWords Services")]),
]
GROUP_OF = {p: g for g in GROUPS for p, _ in g[3]}
LABEL = {p: l for g in GROUPS for p, l in g[3]}
REDIRECTS = {"maid-agency-singapore": "", "test-page": ""}  # duplicates of the homepage / leftover

NAV = [("", "Home"), ("about-us", "About Us"), ("services", "Services"), ("uc-cleaning", "UC Cleaning"),
       ("aircon-servicing", "Aircon"), ("search-maid", "Search Maid"), ("tips-tricks", "Guides"),
       ("faq", "FAQ"), ("testimonial", "Testimonials"), ("contact-us", "Contact Us")]
NAV_OF_GROUP = {"about": "about-us", "services": "services", "cleaning": "uc-cleaning", "aircon": "aircon-servicing",
                "maids": "search-maid", "guides": "tips-tricks", "help": "contact-us"}

FALLBACK_IMG = {
    "about": ("assets/img/training-4.webp", 1400, 933, "Helpers in a classroom lesson at the training centre"),
    "services": ("assets/img/hero-agency.webp", 1035, 690, "Helpers practising infant and elderly care at the training centre"),
    "cleaning": ("assets/img/hero-longterm.webp", 1035, 690, "A cleaner vacuuming a bedroom"),
    "aircon": ("assets/img/aircon-1.webp", 640, 480, "Technician testing an aircon fan coil"),
    "maids": ("assets/img/hero-training.webp", 1035, 690, "A trainer guiding a helper through wheelchair transfer practice"),
    "guides": ("assets/img/training-2.webp", 1400, 933, "A helper practising elderly care with a wheelchair"),
    "help": ("assets/img/training-3.webp", 1400, 933, "Helpers at the United Channel training centre"),
}

# per-page clean-ups of leftovers from the old page builder (sliders, tab bars, empty headings)
DROP = {
    "aircon-servicing": {"start_at": "Experience The Gold Standard in Aircon Servicing with United Channel"},
    "uc-cleaning": {"drop": {"UC Cleaning | Services | Why Choose Us?", "Services", "Book Now", "6344 8807",
                             "Why Choose Us?"}},
    "gallery/deployment": {"drop": {"Show All | Row 1 | Row 2 | Row 3 | Row 4"}},
    "testimonial": {"drop": {"Employer | Maid"}},
    "about-us": {"drop": {"About Us"}},
    # copy clean-up (proofread 2026-12-21)
    "myanmar-maids-singapore": {"drop_idx": {15, 16}},   # closing paragraph + link appeared twice; keep the second
    "myanmar-maid-promo": {"drop_idx": {8}},   # "Why Choose Us?" ribbon graphic, not a photo
    "registration": {"drop": {"In accordance with Singapore Ministry of Manpower directives, please Register to view actual photo of domestic helpers."}},
    "renewal-work-permit": {"drop": {"Click here to view our Renewal of Work Permit or Passport Services."}},   # linked to itself
    "new-maid-transfer": {"drop": {"United Channel Maid Agency Services"}, "drop_idx": {8}},   # COVID-era "Waiver of SHN Fees" (14-day quarantine)
}
H1_OVERRIDE = {
    "about-us": "About United Channel", "training-center": "Our training centre",
    "awards": "Awards", "achievements": "Achievements", "gallery": "Gallery",
    "gallery/maids-in-training": "Maids in training", "gallery/deployment": "Deployment",
    "facetoface": "Advance Placement Scheme", "useful-link": "Useful links", "testimonial": "Testimonials",
    "uc-cleaning": "UC Cleaning: part-time and contract cleaning", "faq": "Frequently asked questions",
    "contact-us": "Contact us", "sitemap": "Sitemap", "services": "Our services",
    "tips-tricks": "Tips & guides for employers", "search-maid": "Search maid", "maid-search-1": "Maid search",
    "fdw-search": "FDW search", "maid-profile": "Maid profile", "login": "Log in", "registration": "Register as a member",
    "our-partner": "Our partner", "google-adwords-services": "Google AdWords services",
    "thank-you-for-your-submission": "Thank you for your submission", "coming-soon": "Coming soon",
    "myanmar-maid-promo": "Myanmar maid promotion",
}
LEDE_OVERRIDE = {
    "services": "Everything we handle for employers, from finding the right helper to the paperwork after she arrives.",
    "tips-tricks": "Short, practical guides for first-time and experienced employers in Singapore.",
    "search-maid": "Filter helpers by nationality and status. Register as a member to see full profiles and photos.",
    "maid-search-1": "Filter helpers by nationality and status. Register as a member to see full profiles and photos.",
    "fdw-search": "Filter foreign domestic workers by nationality and status. Register as a member to see full profiles.",
    "maid-profile": "Each helper's biodata follows Ministry of Manpower standards.",
    "login": "Members can view full helper profiles and actual photos.",
    "sitemap": "Every page on the United Channel website.",
    "contact-us": "Visit us at Katong Shopping Centre, call, WhatsApp or send us a message.",
    "faq": "Answers to the questions employers ask us most.",
    "gallery": "Photos from our training centre and from helpers starting work with their families.",
    "gallery/maids-in-training": "Helpers practising household skills at our training centre.",
    "gallery/deployment": "Helpers on their way to start work with their new families.",
    "testimonial": "What employers and helpers say about United Channel.",
    "awards": "Recognised for our service to Singapore households.",
    "achievements": "Recognised for our service to Singapore households.",
    "coming-soon": "This page is on its way. Please check back soon.",
    "useful-link": "Government and embassy links every employer should bookmark, plus tips for settling in a new helper.",
}

CTA_RE = re.compile(r"^(call|book|contact|request|schedule|whats ?app|hire now|enquire|send email|read more|register now|"
                    r"click here|get|do whatsapp|call now)", re.I)


def page_title(p):
    t = re.sub(r"\s+-\s+United Channel$", "", PAGES[p]["title"]).replace("Sinapore", "Singapore")
    return t


# ---------------------------------------------------------------- helpers
def rel(prefix, path):
    return (prefix + (path + "/" if path else "")) or "./"


def map_href(href, prefix):
    if not href:
        return href
    h = href.strip()
    if h.startswith("//"):
        h = "https:" + h
    m = re.match(r"https?://(www\.)?unitedchannel\.com\.sg/?(.*)$", h)
    if not m:
        return h
    path = m.group(2).split("#")[0].split("?")[0].strip("/")
    fm = re.match(r"faq/([\w-]+)$", path)
    if fm:
        return rel(prefix, "faq") + "#faq-" + fm.group(1)
    if path == "" or path in REDIRECTS:
        return rel(prefix, "")
    if path in PAGES:
        return rel(prefix, path)
    return h  # blog posts and other pages stay on the live site for now


def url_label(href):
    """Readable link text for links whose text on the live site was a raw URL."""
    if "facebook.com" in href:
        return "our Facebook page"
    m = re.match(r"https?://(www\.)?unitedchannel\.com\.sg/?(.*)$", href.strip())
    if m:
        path = m.group(2).split("#")[0].split("?")[0].strip("/")
        if path == "":
            return "our homepage"
        if path in PAGES:
            return TITLE_FIX.get(path) or LABEL.get(path) or page_title(path).split(" | ")[0]
    return None


def fix_inline(h, prefix):
    def relabel(m):
        label = url_label(html.unescape(m.group(1)))
        return f'<a href="{m.group(1)}"{m.group(2)}>{E(label)}</a>' if label else m.group(0)
    h = re.sub(r'<a href="([^"]*)"([^>]*)>\s*(?:https?://|www\.)[^<]*</a>', relabel, h)
    h = re.sub(r'href="([^"]*)"', lambda m: 'href="%s"' % E(map_href(html.unescape(m.group(1)), prefix), True), h)
    h = h.replace("**", "")
    return h


PAGE_ALT = [""]   # fallback alt text for images the live site left undescribed: the page's heading


def img_tag(src_url, alt, prefix, cls="", lazy=True, sizes=None):
    im = IMAGES.get(src_url)
    if not im:
        return ""
    if not (alt or "").strip():
        alt = "Client logo" if im.get("logo") else PAGE_ALT[0]
    a = E(alt or "", True)
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{prefix}{im["src"]}" alt="{a}" width="{im["w"]}" height="{im["h"]}"'
            + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + ">")


def is_cta(b):
    return b["t"] == "p" and len(b["text"]) <= 48 and CTA_RE.match(b["text"]) and "." not in b["text"][:-1]


def cta_link(b, prefix):
    t = b["text"]
    m = re.search(r'href="([^"]+)"', b.get("html", ""))
    if re.search(r"whats ?app", t, re.I):
        return "https://wa.me/6592300333", "WhatsApp 9230 0333"
    if re.match(r"call", t, re.I):
        return "tel:+6563448807", t if re.search(r"\d", t) else "Call 6344 8807"
    if re.search(r"email", t, re.I):
        return "mailto:unitedes@singnet.com.sg", "Email us"
    if m and not m.group(1).startswith("#"):
        return map_href(html.unescape(m.group(1)), prefix), t
    return rel(prefix, "contact-us") + "#enquire", t


# ---------------------------------------------------------------- block rendering
def render_blocks(blocks, prefix, path):
    out, i, n = [], 0, len(blocks)
    while i < n:
        b = blocks[i]
        t = b["t"]

        # quotes (testimonials): quote [+ short name line]
        if t == "quote":
            qs = []
            while i < n and blocks[i]["t"] == "quote":
                q = {"text": blocks[i]["text"], "who": ""}
                i += 1
                while i < n and blocks[i]["t"] == "img" and re.search(r"/imagea\d", blocks[i]["src"]):
                    i += 1
                if i < n and blocks[i]["t"] == "p" and len(blocks[i]["text"]) < 40:
                    q["who"] = blocks[i]["text"]
                    i += 1
                qs.append(q)
            out.append('<div class="quote-grid">' + "".join(
                f'<figure class="qcard"><blockquote>“{E(q["text"].strip("“”\" "))}”</blockquote>'
                + (f'<figcaption>{E(q["who"])}</figcaption>' if q["who"] else "") + "</figure>" for q in qs) + "</div>")
            continue

        # image tiles: img + short title p + optional description p, at least 2 in a row
        tiles, j = [], i
        while j + 1 < n and blocks[j]["t"] == "img" and blocks[j + 1]["t"] == "p" and len(blocks[j + 1]["text"]) <= 40 \
                and not is_cta(blocks[j + 1]):
            tile = {"img": blocks[j], "title": blocks[j + 1]["text"], "desc": ""}
            j += 2
            if j < n and blocks[j]["t"] == "p" and 40 < len(blocks[j]["text"]) <= 220:
                tile["desc"] = blocks[j]["html"]
                j += 1
            tiles.append(tile)
        if len(tiles) >= 2:
            out.append(f'<div class="tiles" style="--cols:{4 if len(tiles) % 4 == 0 else 3 if len(tiles) % 3 == 0 else 2}">' + "".join(
                '<div class="tile">' + img_tag(tl["img"]["src"], tl["img"]["alt"] or tl["title"], prefix)
                + f'<h3>{E(tl["title"])}</h3>' + (f'<p>{fix_inline(tl["desc"], prefix)}</p>' if tl["desc"] else "")
                + "</div>" for tl in tiles) + "</div>")
            i = j
            continue

        # galleries / logo walls: 3+ images in a row
        if t == "img":
            run = []
            while i < n and blocks[i]["t"] == "img":
                if blocks[i]["src"] in IMAGES and not re.search(r"/imagea\d", blocks[i]["src"]):
                    run.append(blocks[i])
                i += 1
            if not run:
                continue
            # tiny icons (old page-builder decorations, ~71px) never join photo pairs or galleries
            icons = [r for r in run if IMAGES[r["src"]]["w"] <= 120 and not IMAGES[r["src"]].get("logo")]
            icon_html = ('<div class="icon-row">' + "".join(
                f'<figure class="pic-icon">{img_tag(r["src"], r["alt"], prefix)}</figure>' for r in icons) + "</div>") if icons else ""
            run = [r for r in run if r not in icons]
            if not run:
                out.append(icon_html)
                continue
            if len(run) >= 3:
                small = all(IMAGES[r["src"]]["w"] <= 420 for r in run)
                logos = all(IMAGES[r["src"]].get("logo") for r in run) or \
                    (small and all(r["src"].lower().endswith(".png") for r in run))
                cls = "logos" if logos else "gallery"
                k = len(run)
                # fullest last row wins; ties prefer 4, then 3, then 5 columns
                cols = min((4, 3, 5), key=lambda c: (-(k % c or c) / c, (4, 3, 5).index(c)))
                style = f' style="--cols:{cols}"' if cls == "gallery" else ""
                out.append(f'<div class="{cls}"{style}>' + "".join(
                    f'<figure>{img_tag(r["src"], r["alt"], prefix)}</figure>' for r in run) + "</div>")
            elif len(run) == 2:
                def fig(r):   # banners/ads far from 4:3 are shown whole rather than cropped
                    im = IMAGES[r["src"]]
                    fit = abs(im["w"] / im["h"] - 4 / 3) > 0.35
                    return f'<figure{" class=\"fit\"" if fit else ""}>{img_tag(r["src"], r["alt"], prefix)}</figure>'
                out.append('<div class="pair">' + "".join(fig(r) for r in run) + "</div>")
            else:
                r = run[0]
                w = IMAGES[r["src"]]["w"]
                # small photo (no bigger original exists): sit it beside the heading/text that follows,
                # at close to its real size, instead of stretching it soft across the column
                if 300 <= w < 600 and not icons:
                    j, k = i, 0
                    if j < n and blocks[j]["t"] == "h" and blocks[j]["lvl"] >= 2:
                        j += 1
                    while j < n and blocks[j]["t"] == "p" and not is_cta(blocks[j]) and k < 2:
                        j += 1
                        k += 1
                    if k:
                        body = render_blocks(blocks[i:j], prefix, path)
                        out.append(f'<div class="media"><figure>{img_tag(r["src"], r["alt"], prefix)}</figure>'
                                   f'<div class="media-text">{body}</div></div>')
                        i = j
                        continue
                whole = w / IMAGES[r["src"]]["h"] > 2   # wide banners/ads carry text: never crop them
                out.append(f'<figure class="pic{" pic-sm" if w < 300 else ""}{" pic-whole" if whole else ""}">{img_tag(r["src"], r["alt"], prefix)}</figure>')
            if icon_html:
                out.append(icon_html)
            continue

        # heading cards: 3+ same-level headings (h3-h5) each followed by up to 2 short paragraphs
        if t == "h" and b["lvl"] >= 3:
            lvl, units, j = b["lvl"], [], i
            while j < n and blocks[j]["t"] == "h" and blocks[j]["lvl"] == lvl:
                u = {"h": blocks[j]["text"], "ps": []}
                j += 1
                while j < n and blocks[j]["t"] == "p" and not is_cta(blocks[j]) and len(u["ps"]) < 2:
                    u["ps"].append(blocks[j]["html"])
                    j += 1
                units.append(u)
            total = sum(len(re.sub("<[^>]+>", "", p)) for u in units for p in u["ps"])
            if len(units) >= 3 and all(not u["ps"] for u in units):
                out.append('<ul class="ticks">' + "".join(f"<li>{E(u['h'])}</li>" for u in units) + "</ul>")
                i = j
                continue
            if len(units) >= 3 and total / len(units) <= 260:
                out.append(f'<div class="cards{" cards-3" if len(units) % 3 == 0 and len(units) % 2 else ""}">' + "".join(
                    f'<div class="card"><h3>{E(u["h"].rstrip(":"))}</h3>' + "".join(f"<p>{fix_inline(p, prefix)}</p>" for p in u["ps"])
                    + "</div>" for u in units) + "</div>")
                i = j
                continue

        if t == "h":
            lvl = 2 if b["lvl"] <= 2 else 3
            txt = re.sub(r"^●\s*", "", b["text"])
            out.append(f"<h{lvl}>{E(txt)}</h{lvl}>")
        elif t == "p":
            if is_cta(b):
                acts = []
                while i < n and is_cta(blocks[i]):
                    if not re.match(r"read more", blocks[i]["text"], re.I):
                        acts.append(cta_link(blocks[i], prefix))
                    i += 1
                if acts:
                    out.append('<p class="cta-row">' + "".join(
                        f'<a class="btn {"btn-blue" if k == 0 else "btn-ghost"}" href="{E(h, True)}">{E(l)}</a>'
                        for k, (h, l) in enumerate(acts)) + "</p>")
                continue
            if re.match(r"^\[.*\]$", b["text"]):  # unrendered WordPress shortcode
                i += 1
                continue
            out.append(f"<p>{fix_inline(b['html'], prefix)}</p>")
        elif t == "list":
            tag = "ol" if b["ordered"] else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{fix_inline(h, prefix)}</li>" for h in b["html"]) + f"</{tag}>")
        elif t == "table":
            rows = b["rows"]
            out.append('<div class="table-wrap"><table>' + "".join(
                "<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")
        elif t == "form":
            out.append(enquiry_form(path))
        i += 1
    return "\n".join(out)


def enquiry_form(path, title="Send us an enquiry"):
    fid = "f-" + re.sub(r"\W+", "-", path or "home")
    return f'''<form class="form-card demo-form" id="enquire" aria-labelledby="{fid}">
  <h2 id="{fid}">{E(title)}</h2>
  <div class="form-grid">
    <label>Name<input name="name" autocomplete="name" required></label>
    <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
    <label class="full">Email<input name="email" type="email" autocomplete="email"></label>
    <label class="full">How can we help?<textarea name="msg" rows="4"></textarea></label>
  </div>
  <button class="btn btn-blue" type="submit">Send enquiry</button>
  <p class="form-note" role="status">Preview only: this form does not send yet.</p>
</form>'''


# ---------------------------------------------------------------- page shell
def nav_html(prefix, current_nav):
    items = "".join(
        f'<li><a href="{rel(prefix, p)}"{" aria-current=\"page\"" if p == current_nav else ""}>{E(l)}</a></li>' for p, l in NAV)
    return f'''<nav id="mainNav" aria-label="Main">
      <ul>
        {items}
      </ul>
    </nav>'''


def header_html(prefix, current_nav):
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar">
  <div class="wrap">
    <div><span>EA Licence 07C4306 · 11C4954</span></div>
    <div><span>Call <a href="tel:+6563448807" data-cms="phone">6344 8807</a></span><span>WhatsApp <a href="https://wa.me/6592300333">9230 0333</a></span></div>
  </div>
</div>

<header>
  <div class="wrap">
    <a class="logo" href="{rel(prefix, '')}" aria-label="United Channel Employment Agency, home"><img src="{prefix}assets/img/logo.png" alt="United Channel" width="180" height="131"></a>
    <button class="menu-btn" type="button" id="menuBtn" aria-expanded="false" aria-controls="mainNav"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h14" stroke="currentColor" stroke-width="2"/></svg>Menu</button>
    {nav_html(prefix, current_nav)}
  </div>
</header>'''


def footer_links(prefix):
    links = [("", "Home"), ("about-us", "About Us"), ("services", "Services"), ("aircon-servicing", "Aircon Servicing"),
             ("training-center", "Training Centre"), ("awards", "Awards"), ("contact-us", "Our Location"),
             ("useful-link", "Useful Links"), ("sitemap", "Sitemap")]
    return "".join(f'<li><a href="{rel(prefix, p)}">{E(l)}</a></li>' for p, l in links)


def reach_html(prefix):
    return f'''<section class="reach" id="contact" aria-labelledby="c-t">
  <div class="wrap reach-grid">
    <div class="reach-copy">
      <h2 id="c-t">Contact the <b>No. 1 Singapore maid agency</b></h2>
      <p>Visit our office at Katong Shopping Centre, or call or WhatsApp us. We will help you find the right helper.</p>
      <div class="acts"><a class="btn btn-light" href="tel:+6563448807">Call 6344 8807</a><a class="btn btn-dark" href="https://wa.me/6592300333">WhatsApp 9230 0333</a></div>
    </div>
    <dl class="cinfo">
      <div><dt>Visit</dt><dd>#01-23/24/25 Katong Shopping Centre, 865 Mountbatten Road, Singapore 437844<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Katong+Shopping+Centre+865+Mountbatten+Road+Singapore+437844">Get directions</a></dd></div>
      <div><dt>Call</dt><dd><a href="tel:+6563448807">6344 8807</a> · <a href="tel:+6563450806">6345 0806</a><br><a href="tel:+6597371024">9737 1024</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:unitedes@singnet.com.sg">unitedes@<wbr>singnet.com.sg</a></dd></div>
    </dl>
  </div>
</section>'''


def footer_html(prefix):
    return f'''<footer>
  <div class="wrap"><div class="fbrand">
    <a class="flogo" href="{rel(prefix, '')}"><span class="tile"><img src="{prefix}assets/img/logo.png" alt="" width="180" height="131"></span><span><strong>United Channel</strong><small>Employment Agency Pte Ltd · Since 2007</small></span></a>
    <a class="social" href="https://www.facebook.com/unitedchannel/"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8v3h2.6V21h2.9z"/></svg>Follow us on Facebook</a>
  </div></div>
  <div class="wrap foot-grid">
    <div>
      <h3>Maid Agency Singapore</h3>
      <p>Founded in 2007, United Channel has been growing steadily over the years to become one of the major players in the industry. Our main objective is to help working Singaporeans with their household chores.</p>
      <p>Licence No. 07C4306<br>Licence No. 11C4954</p>
    </div>
    <div>
      <h3>Quick Links</h3>
      <ul class="links">
        {footer_links(prefix)}
      </ul>
    </div>
    <div class="contact">
      <h3>Contact Us</h3>
      <dl>
        <dt>Address</dt><dd>865 Mountbatten Road<br>#01-23/24/25 Katong Shopping Centre<br>Singapore 437844</dd>
        <dt>Phone</dt><dd><a href="tel:+6563448807">6344 8807</a> · <a href="tel:+6563450806">6345 0806</a><br><a href="tel:+6597371024">9737 1024</a> · <a href="https://wa.me/6592300333">9230 0333</a> (WhatsApp)</dd>
        <dt>Email</dt><dd><a href="mailto:unitedes@singnet.com.sg">unitedes@singnet.com.sg</a></dd>
      </dl>
    </div>
  </div>
  <div class="legal"><div class="wrap">
    <span>© 2026 United Channel Employment Agency, Singapore. All rights reserved.</span>
    <span>Registration No. 201605261D</span>
  </div></div>
</footer>'''


def head_html(prefix, title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, True)}">
<link rel="preload" href="{prefix}assets/fonts/Figtree-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/Figtree-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="{prefix}favicon.ico" sizes="48x48">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{prefix}favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}assets/css/site.css">
</head>
<body class="inner">
'''


def page_hero(prefix, path, h1, lede, img, actions=True):
    g = GROUP_OF.get(path)
    crumbs = [f'<li><a href="{rel(prefix, "")}">Home</a></li>']
    if g and g[2] != path:
        crumbs.append(f'<li><a href="{rel(prefix, g[2])}">{E(g[1])}</a></li>')
    crumbs.append(f'<li aria-current="page">{E(LABEL.get(path, h1))}</li>')
    media = ""
    if img:
        src, w, h, alt = img
        wide = " ph-wide" if "banner-final-2" in src else ""
        media = f'<div class="ph-media{wide}"><img src="{prefix}{src}" alt="{E(alt, True)}" width="{w}" height="{h}" fetchpriority="high"></div>'
    acts = ('<div class="ph-acts"><a class="btn btn-sun" href="tel:+6563448807">Call 6344 8807</a>'
            '<a class="btn btn-light" href="https://wa.me/6592300333">WhatsApp us</a></div>') if actions else ""
    return f'''<section class="page-hero" aria-labelledby="pt">
  <div class="wrap">
    <div class="ph-panel{'' if media else ' ph-solo'}">
      <div class="ph-copy">
        <nav class="crumbs" aria-label="Breadcrumb"><ol>{''.join(crumbs)}</ol></nav>
        <h1 id="pt">{E(h1)}</h1>
        {f'<p class="lede">{lede}</p>' if lede else ''}
        {acts}
      </div>
      {media}
    </div>
  </div>
</section>'''


# web-agency sales copy that sat on the old site (not United Channel content): kept at its URL, linked from nowhere
UNLISTED = {"our-partner", "google-adwords-services"}
HIDE_SIDE = {"thank-you-for-your-submission", "coming-soon", "maid-search-1", "fdw-search"} | UNLISTED


def aside_html(prefix, path):
    g = GROUP_OF.get(path)
    sib = ""
    if g and len(g[3]) > 1:
        sib = (f'<div class="side-card"><h2>{E(g[1])}</h2><ul class="side-links">' + "".join(
            f'<li><a href="{rel(prefix, p)}"{" aria-current=\"page\"" if p == path else ""}>{E(l)}</a></li>'
            for p, l in g[3] if p not in HIDE_SIDE or p == path) + "</ul></div>")
    return f'''<aside class="side" aria-label="Contact and related pages">
  <div class="side-card side-talk">
    <h2>Talk to us</h2>
    <p>Our team at Katong Shopping Centre can answer your questions the same day.</p>
    <a class="btn btn-sun" href="tel:+6563448807">Call 6344 8807</a>
    <a class="btn btn-blue" href="https://wa.me/6592300333">WhatsApp 9230 0333</a>
    <dl><dt>Mon to Fri</dt><dd>10am to 8pm</dd><dt>Sat, Sun</dt><dd>10am to 7pm</dd><dt>Public holidays</dt><dd>10am to 6pm</dd></dl>
  </div>
  {sib}
</aside>'''


TITLE_FIX = {   # live-site titles that were wrong, duplicated or misspelt
    "maid-search-1": "Maid Search Results",        # live site used "Search Maid" for two pages
    "facetoface": "Advance Placement Scheme",       # live title was "Refer to Friend"
    "training-center": "Training Centre",
    "testimonial": "Testimonials",
    "google-adwords-services": "Google AdWords Services",
    "tips-tricks": "Tips & Guides for Employers",
}


DESC_FIX = {   # live descriptions that describe the wrong service
    "uc-cleaning": "Part-time, one-time and contract cleaning for homes and offices in Singapore by UC Cleaning, part of United Channel. Call 6344 8807 or WhatsApp 9230 0333.",
}


def meta_desc(desc, title):
    d = re.sub(r"\s+", " ", re.sub("<[^>]+>", "", desc or "")).strip()
    if not d:
        d = (f"{title.split(' | ')[0]}. United Channel Employment Agency, Katong Shopping Centre, "
             "Singapore. Call 6344 8807 or WhatsApp 9230 0333.")
    if len(d) > 158:
        d = d[:155].rsplit(" ", 1)[0].rstrip(",.;:-") + "…"
    return d


def write_page(path, title, desc, hero, body, prefix, with_aside=True, extra_js=""):
    desc = meta_desc(DESC_FIX.get(path, desc), title)
    g = GROUP_OF.get(path)
    current_nav = NAV_OF_GROUP.get(g[0]) if g else None
    if path in ("faq", "testimonial", "uc-cleaning", "aircon-servicing", "services", "about-us", "search-maid", "tips-tricks", "contact-us"):
        current_nav = path if path in dict(NAV) else current_nav
    main = (f'<div class="wrap page-body{" no-side" if not with_aside else ""}"><article class="prose">\n{body}\n</article>'
            + (aside_html(prefix, path) if with_aside else "") + "</div>")
    doc = (head_html(prefix, title, desc) + header_html(prefix, current_nav)
           + f'\n\n<main id="main">\n{hero}\n<section class="sec page-sec">{main}</section>\n{reach_html(prefix)}\n</main>\n\n'
           + footer_html(prefix) + f'\n<script src="{prefix}assets/js/site.js"></script>\n{extra_js}</body>\n</html>\n')
    out = SITE / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)


def redirect_page(path, to_path):
    prefix = "../" * (path.count("/") + 1)
    target = rel(prefix, to_path)
    out = SITE / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<title>Redirecting</title><meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}"></head>
<body><p><a href="{target}">Continue to United Channel</a></p>
<script>location.replace({json.dumps(target)} + location.hash)</script></body></html>
''')


# ---------------------------------------------------------------- generic page
from copy_fixes import FIXES
FIX_HITS = {}   # (path, old) -> times applied, to report fixes that no longer match


def apply_fixes(path, blocks):
    def fix(sv):
        for fp, a, b in FIXES:
            if (fp == "*" or fp == path) and a in sv:
                FIX_HITS[(fp, a)] = FIX_HITS.get((fp, a), 0) + sv.count(a)
                sv = sv.replace(a, b)
        return sv
    for b in blocks:
        for k in ("text", "html", "alt"):
            if isinstance(b.get(k), str):
                b[k] = fix(b[k])
        if isinstance(b.get("items"), list):
            b["items"] = [fix(x) if isinstance(x, str) else x for x in b["items"]]
        if isinstance(b.get("rows"), list):
            b["rows"] = [[fix(c) if isinstance(c, str) else c for c in r] for r in b["rows"]]
    return blocks


def prepare(path):
    p = PAGES[path]
    blocks = apply_fixes(path, [dict(b) for b in p["blocks"]])
    d = DROP.get(path, {})
    if "drop_idx" in d:   # by position, for blocks repeated word for word on the live page
        blocks = [b for i, b in enumerate(blocks) if i not in d["drop_idx"]]
    if "start_at" in d:
        k = next(i for i, b in enumerate(blocks) if b.get("text") == d["start_at"])
        blocks = blocks[k:]
    if "drop" in d:
        blocks = [b for b in blocks if not (
            (b.get("text") in d["drop"]) or (b["t"] == "list" and " | ".join(b["items"]) in d["drop"]))]
    title = page_title(path)
    # hero h1: explicit h1, else descriptive h4/h5 right after the page-title h2, else the title
    h1 = H1_OVERRIDE.get(path)
    if blocks and blocks[0]["t"] == "h" and blocks[0]["lvl"] == 2 and blocks[0]["text"].replace("Sinapore", "Singapore") in (title, p["title"]):
        blocks.pop(0)
    while blocks and blocks[0]["t"] == "h" and blocks[0]["lvl"] == 2 and h1 and \
            re.sub(r"\W", "", blocks[0]["text"].lower())[:8] == re.sub(r"\W", "", (LABEL.get(path) or h1).lower())[:8]:
        blocks.pop(0)
    if not h1:
        idx = next((i for i, b in enumerate(blocks[:4]) if b["t"] == "h" and b["lvl"] == 1), None)
        if idx is not None:
            h1 = blocks.pop(idx)["text"]
        elif blocks and blocks[0]["t"] == "h" and blocks[0]["lvl"] >= 4 and len(blocks[0]["text"]) > 12:
            h1 = blocks.pop(0)["text"]
        else:
            h1 = title.split(" | ")[0]
    # hero image: first banner/wide image near the top
    img = None
    for i, b in enumerate(blocks[:6]):
        if b["t"] == "img" and b["src"] in IMAGES and IMAGES[b["src"]]["w"] >= 600 \
                and not re.search(r"web-banner|airport-shuttle|banner-next|UC-Ad", b["src"]):
            im = IMAGES[b["src"]]
            img = (im["src"], im["w"], im["h"], b["alt"] or h1)
            blocks.pop(i)
            break
    # drop the CTA line that sat under the old banner
    if blocks and is_cta(blocks[0]):
        blocks.pop(0)
    lede = E(LEDE_OVERRIDE[path]) if path in LEDE_OVERRIDE else None
    if not lede:
        for i, b in enumerate(blocks[:4]):
            if b["t"] == "h":
                break
            if b["t"] == "p" and 60 < len(b["text"]) < 420:
                lede = fix_inline(b["html"], "../" * (path.count("/") + 1))
                blocks.pop(i)
                break
    if not img:
        g = GROUP_OF.get(path)
        img = FALLBACK_IMG[g[0]] if g else None
    desc = p["desc"] or re.sub("<[^>]+>", "", lede or "")[:155]
    for fp, a, b in FIXES:
        if (fp == "*" or fp == path) and a in desc:
            FIX_HITS[(fp, a)] = FIX_HITS.get((fp, a), 0) + 1
            desc = desc.replace(a, b)
    return title, h1, lede, img, blocks, desc


def build_generic(path, body_override=None, with_aside=True, extra_js="", hero_img=True):
    prefix = "../" * (path.count("/") + 1)
    title, h1, lede, img, blocks, desc = prepare(path)
    PAGE_ALT[0] = re.sub("<[^>]+>", "", h1 or title)
    title = TITLE_FIX.get(path, title)
    body = body_override(prefix, blocks) if body_override else render_blocks(blocks, prefix, path)
    hero = page_hero(prefix, path, h1, lede, img if hero_img else None)
    write_page(path, title + " | United Channel", desc, hero, body, prefix, with_aside, extra_js)


# ---------------------------------------------------------------- special pages
def faq_body(prefix, _blocks):
    items = []
    for path, p in PAGES.items():
        m = re.match(r"faq/([\w-]+)$", path)
        if not m:
            continue
        bl = apply_fixes("faq", [dict(b) for b in p["blocks"]])
        q = re.sub(r"\s+-\s+United Channel$", "", p["title"])
        if bl and bl[0].get("text") == q:
            bl = bl[1:]
        bl = [b for b in bl if not (b["t"] == "p" and re.fullmatch(r"https?://\S+", b["text"]))]
        items.append((m.group(1), q, render_blocks(bl, prefix, path)))
    order = {k: i for i, k in enumerate(["1", "2", "3", "4", "5", "6", "7", "8", "9-2", "90", "91", "92"])}
    items.sort(key=lambda x: order.get(x[0], 99))
    return '<div class="faq-list">' + "".join(
        f'<details class="faq" id="faq-{k}"><summary>{E(q)}</summary><div class="faq-a">{a}</div></details>'
        for k, q, a in items) + "</div>"


FAQ_JS = '''<script>
{ const open = () => { const d = location.hash && document.querySelector(location.hash); if (d && d.tagName === 'DETAILS') { d.open = true; d.scrollIntoView(); } };
  addEventListener('hashchange', open); open(); }
</script>
'''


def contact_body(prefix, blocks):
    return f'''<div class="contact-split">
  {enquiry_form("contact-us", "Send us a message")}
  <div class="loc-cards">
    <div class="side-card"><h2>Main office</h2><p>865 Mountbatten Road, #01-23/24/25<br>Katong Shopping Centre, Singapore 437844</p>
      <dl><dt>Tel</dt><dd><a href="tel:+6563448807">6344 8807</a></dd><dt>Fax</dt><dd>6345 0806</dd><dt>Email</dt><dd><a href="mailto:unitedes@singnet.com.sg">unitedes@singnet.com.sg</a></dd><dt>Contact</dt><dd>Sharon, Jo, Pauline, Alice</dd></dl>
      <a class="go" href="https://www.google.com/maps/search/?api=1&amp;query=Katong+Shopping+Centre+865+Mountbatten+Road+Singapore+437844">Get directions</a></div>
    <div class="side-card"><h2>Training centre</h2><p>865 Mountbatten Road, #01-22<br>Katong Shopping Centre, Singapore 437844</p>
      <dl><dt>Tel</dt><dd><a href="tel:+6563448807">6344 8807</a></dd><dt>Fax</dt><dd>6348 6007</dd></dl></div>
    <div class="side-card"><h2>Opening hours</h2>
      <dl><dt>Mon to Fri</dt><dd>10.00 am to 8.00 pm</dd><dt>Sat, Sun</dt><dd>10.00 am to 7.00 pm</dd><dt>Public holidays</dt><dd>10.00 am to 6.00 pm</dd></dl></div>
  </div>
</div>'''


def hub_body(prefix, items, note=""):
    cards = []
    for path in items:
        if path not in PAGES:
            continue
        t, h1, lede, img, _b, desc = prepare(path)
        src, w, h, alt = img
        cards.append(f'''<a class="hub-card" href="{rel(prefix, path)}">
  <img src="{prefix}{src}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">
  <span class="hub-txt"><strong>{E(LABEL.get(path, h1))}</strong><span>{E(re.sub("<[^>]+>", "", desc or "")[:120].rsplit(" ", 1)[0])}…</span></span>
</a>''')
    k = len(cards)
    cols = 4 if k % 4 == 0 else 3 if k % 3 == 0 or k in (5, 7) else 4
    return (f"<p>{note}</p>" if note else "") + f'<div class="hub-grid" style="--cols:{cols}">' + "".join(cards) + "</div>"


def services_body(prefix, _b):
    svc = [p for p, _ in GROUPS[1][3] if p not in ("services", "myanmar-maid-promo")]
    return ('<h2>Helper services</h2>' + hub_body(prefix, svc)
            + '<h2>Cleaning and aircon</h2>' + hub_body(prefix, ["uc-cleaning", "aircon-servicing", "aircon-servicing/installation",
                                                                 "aircon-servicing/maintenance-and-repair", "aircon-servicing/chemical-wash",
                                                                 "aircon-servicing/cleaning"]))


def guides_body(prefix, _b):
    g = [p for p, _ in GROUPS[5][3] if p not in ("tips-tricks",)]
    return hub_body(prefix, g) + f'<p class="cta-row"><a class="btn btn-blue" href="{LIVE}blog/">Read the full blog</a></p>'


def sitemap_body(prefix, _b):
    out = ['<div class="sitemap">']
    for key, name, hub, pages in GROUPS:
        out.append(f'<div class="side-card"><h2>{E(name)}</h2><ul class="side-links">' + "".join(
            f'<li><a href="{rel(prefix, p)}">{E(l)}</a></li>' for p, l in pages if p not in UNLISTED) + "</ul></div>")
    out.append("</div>")
    return "".join(out)


SAMPLE_MAIDS = [
    ("Aye Aye", "Fresh", 28, "Myanmar"), ("Siti Rahma", "Transfer", 34, "Indonesian"),
    ("Maria Lourdes", "Ex-SIN", 39, "Filipino"), ("Thin Thin", "Transfer", 31, "Myanmar"),
    ("Nwe Ni", "Fresh", 25, "Myanmar"), ("Dewi Lestari", "Ex-SIN", 36, "Indonesian"),
    ("Joy Santos", "Fresh", 29, "Filipino"), ("Khin Mar", "Ex-SIN", 41, "Myanmar"),
]


def search_body(prefix, _b):
    data = json.dumps([{"n": n, "st": s, "age": a, "nat": nt} for n, s, a, nt in SAMPLE_MAIDS])
    return f'''<form class="finder finder-page" id="finder" aria-label="Search maids">
  <div class="finder-row">
    <label>Nationality<select name="nat"><option value="">Any</option><option>Filipino</option><option>Indonesian</option><option>Myanmar</option></select></label>
    <label>Status<select name="st"><option value="">Any</option><option>Fresh</option><option>Transfer</option><option>Ex-SIN</option></select></label>
    <button class="btn btn-blue" type="submit">Search maids</button>
  </div>
</form>
<ul class="maids maids-page" id="maidList" aria-live="polite"></ul>
<p class="note">Sample profiles for this preview. The live site will show real profiles from the maid database.</p>
<div class="band reg"><div class="band-row"><p>Register as a member to view profile details and actual photos of our maids.</p><a class="btn btn-light" href="{rel(prefix, 'registration')}">Register as a member</a></div></div>
<script>
{{
  const maids = {data};
  const esc = s => String(s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
  const list = document.getElementById('maidList'), f = document.getElementById('finder');
  const render = () => {{
    const rows = maids.filter(m => (!f.nat.value || m.nat === f.nat.value) && (!f.st.value || m.st === f.st.value));
    list.innerHTML = rows.length ? rows.map(m => `<li class="maid"><div class="avatar" aria-hidden="true">${{esc(m.n.split(' ').map(w => w[0]).join('').slice(0,2))}}</div><div><h3>${{esc(m.n)}}</h3><p class="meta">${{m.age}} yrs · ${{esc(m.nat)}}</p><span class="tag tag-${{esc(m.st)}}">${{esc(m.st)}}</span></div><a class="go" href="{rel(prefix, 'maid-profile')}">View full profile</a></li>`).join('')
      : '<li class="empty">No sample profiles match this search. Call 6344 8807 and we will find one for you.</li>';
  }};
  f.addEventListener('submit', e => {{ e.preventDefault(); render(); }});
  f.addEventListener('change', render);
  render();
}}
</script>'''


def profile_body(prefix, _b):
    return f'''<div class="profile">
  <div class="profile-card">
    <div class="avatar avatar-lg" aria-hidden="true">AA</div>
    <div><h2>Aye Aye</h2><p class="meta">Sample profile</p><span class="tag tag-Fresh">Fresh</span></div>
  </div>
  <div class="table-wrap"><table>
    <tr><th>Nationality</th><td>Myanmar</td></tr><tr><th>Age</th><td>28</td></tr>
    <tr><th>Status</th><td>Fresh</td></tr><tr><th>Languages</th><td>Burmese, basic English</td></tr>
    <tr><th>Skills</th><td>Housekeeping, cooking, infant care</td></tr><tr><th>Training</th><td>United Channel training centre, Katong</td></tr>
  </table></div>
  <p class="note">Sample data for this preview. Real biodata follows Ministry of Manpower standards and needs a member log-in.</p>
  <p class="cta-row"><a class="btn btn-blue" href="{rel(prefix, 'registration')}">Register to view</a><a class="btn btn-ghost" href="{rel(prefix, 'search-maid')}">Back to search</a></p>
</div>'''


def account_body(kind):
    def body(prefix, _b):
        if kind == "login":
            fields = '''<label class="full">Email or username<input name="user" autocomplete="username" required></label>
    <label class="full">Password<input name="pw" type="password" autocomplete="current-password" required></label>'''
            btn, alt = "Log in", f'New here? <a href="{rel(prefix, "registration")}">Register as a member</a>.'
            intro = ""
        else:
            fields = '''<label>Full name<input name="name" autocomplete="name" required></label>
    <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
    <label class="full">Email<input name="email" type="email" autocomplete="email" required></label>
    <label class="full">Password<input name="pw" type="password" autocomplete="new-password" required></label>'''
            btn, alt = "Create account", f'Already a member? <a href="{rel(prefix, "login")}">Log in</a>.'
            intro = "<p>In accordance with Singapore Ministry of Manpower directives, please register to view actual photos of domestic helpers.</p>"
        return f'''{intro}<form class="form-card demo-form narrow" aria-label="{btn}">
  <div class="form-grid">{fields}</div>
  <button class="btn btn-blue" type="submit">{btn}</button>
  <p class="form-alt">{alt}</p>
  <p class="form-note" role="status">Preview only: accounts are not created yet.</p>
</form>'''
    return body


def links_body(prefix, blocks):
    names = {"MOM": ("Ministry of Manpower", "https://www.mom.gov.sg/"),
             "Myanmar Embassy": ("Embassy of Myanmar", ""), "EOP": ("Employer Orientation Programme", ""),
             "Philippine Embassy": ("Embassy of the Philippines", ""), "AEAs": ("Association of Employment Agencies", ""),
             "Levy": ("Foreign domestic worker levy", ""), "Indonesia Embassy": ("Embassy of Indonesia", ""),
             "IRAS": ("Inland Revenue Authority", "https://www.iras.gov.sg/"), "Facebook": ("United Channel on Facebook", "https://www.facebook.com/unitedchannel/")}
    cards, rest = [], []
    for b in blocks:
        if b["t"] == "p" and b["text"] in names:
            m = re.search(r'href="([^"]+)"', b["html"])
            href = html.unescape(m.group(1)) if m else names[b["text"]][1]
            cards.append(f'<a class="link-card" href="{E(href, True)}"><strong>{E(b["text"])}</strong><span>{E(names[b["text"]][0])}</span></a>')
        else:
            rest.append(b)
    return '<div class="link-grid">' + "".join(cards) + "</div>" + render_blocks(rest, prefix, "useful-link")


def awards_body(prefix, blocks):
    txt = next((b["html"] for b in blocks if b["t"] == "p" and len(b["text"]) > 80), "")
    return (f"<p>{fix_inline(txt, prefix)}</p>" if txt else "") + f'''<div class="awards awards-page">
  <figure><img src="{prefix}assets/img/award-singapore-brands-2012.png" alt="Singapore Brands 2012/2013 certificate presented to United Channel Employment Agency Pte Ltd" width="250" height="186" loading="lazy"><figcaption>Singapore Brand Awards 2012/2013</figcaption></figure>
  <figure><img src="{prefix}assets/img/award-asia-pacific-brands-2012.png" alt="2012 Asia Pacific Brands Award medal" width="241" height="197" loading="lazy"><figcaption>Asia Pacific Brands Awards 2012</figcaption></figure>
</div>'''


def simple_body(msg, links):
    def body(prefix, _b):
        return f"<p>{msg}</p>" + '<p class="cta-row">' + "".join(
            f'<a class="btn {"btn-blue" if i == 0 else "btn-ghost"}" href="{rel(prefix, p)}">{E(l)}</a>' for i, (p, l) in enumerate(links)) + "</p>"
    return body


SPECIAL = {
    "faq": dict(body_override=faq_body, extra_js=FAQ_JS),
    "contact-us": dict(body_override=contact_body, with_aside=False),
    "services": dict(body_override=services_body, with_aside=False),
    "tips-tricks": dict(body_override=guides_body, with_aside=False),
    "sitemap": dict(body_override=sitemap_body, with_aside=False),
    "search-maid": dict(body_override=search_body, with_aside=False),
    "maid-search-1": dict(body_override=search_body, with_aside=False),
    "fdw-search": dict(body_override=search_body, with_aside=False),
    "maid-profile": dict(body_override=profile_body),
    "login": dict(body_override=account_body("login")),
    "registration": dict(body_override=account_body("registration")),
    "useful-link": dict(body_override=links_body),
    "awards": dict(body_override=awards_body),
    "achievements": dict(body_override=awards_body),
    "gallery": dict(with_aside=False), "gallery/deployment": dict(with_aside=False),
    "gallery/maids-in-training": dict(with_aside=False), "testimonial": dict(with_aside=False),
    "thank-you-for-your-submission": dict(body_override=simple_body(
        "Your message has been sent successfully. Our team will get back to you shortly.", [("", "Back to home"), ("search-maid", "Search maids")])),
    "coming-soon": dict(body_override=simple_body(
        "Meanwhile, you can search our maids or call us on 6344 8807.", [("search-maid", "Search maids"), ("contact-us", "Contact us")])),
}


# ---------------------------------------------------------------- homepage link patch
def patch_home():
    f = SITE / "index.html"
    s = f.read_text()
    s = re.sub(r'<nav id="mainNav" aria-label="Main">.*?</nav>', nav_html("", ""), s, flags=re.S)
    s = s.replace('<a href="./" aria-current="page">Home</a>', '<a href="./" aria-current="page">Home</a>')
    s = s.replace('<li><a href="./">Home</a></li>', '<li><a href="./" aria-current="page">Home</a></li>', 1)
    s = re.sub(r'(<h3>Quick Links</h3>\s*<ul class="links">).*?(</ul>)', lambda m: m.group(1) + footer_links("") + m.group(2), s, flags=re.S)
    more = {"Recruitment": "recruitments", "New Maid Transfer Application": "new-maid-transfer",
            "Direct Hire Application": "direct-hire-application", "Renewal of Work Permit / Passport": "renewal-work-permit",
            "Cancellation of Work Permit": "cancellation-work-permit", "Arrangement for Medical Check Up": "arrangement-medical-check-up",
            "Personal / Medical Insurance &amp; Security Bond": "personal-medical-insurance",
            "Overseas &amp; Local Training": "overseas-local-training", "Consultation &amp; Counselling": "consultation-counselling",
            "Housing Services": "housing-services", "Holiday Drop Off": "holiday-drop-off", "Airport Shuttle Service": "airport-shuttle-service"}
    for label, p in more.items():
        s = re.sub(r'<li><a href="[^"]*">' + re.escape(label) + "</a></li>", f'<li><a href="{p}/">{label}</a></li>', s)
    reps = [
        ('<a class="more go" href="#maids">Search maids</a>', '<a class="more go" href="search-maid/">Search maids</a>'),
        ('<h3>Contracted cleaning</h3><p>Residential cleaning for HDB, condos and landed homes, plus office, contractual and ad-hoc cleaning.</p><a class="more go" href="#contact">Get a quote</a>',
         '<h3>Contracted cleaning</h3><p>Residential cleaning for HDB, condos and landed homes, plus office, contractual and ad-hoc cleaning.</p><a class="more go" href="uc-cleaning/">Get a quote</a>'),
        ('<p class="price">From $18/hr</p><a class="more go" href="#contact">Book a cleaner</a>', '<p class="price">From $18/hr</p><a class="more go" href="uc-cleaning/">Book a cleaner</a>'),
        ('maintenance and repair.</p><a class="more go" href="#contact">Book a technician</a>', 'maintenance and repair.</p><a class="more go" href="aircon-servicing/">Book a technician</a>'),
        ('<a class="go" href="#about">See our training</a>', '<a class="go" href="training-center/">See our training</a>'),
        ('<a class="btn btn-light" href="#contact">Register as a member</a>', '<a class="btn btn-light" href="registration/">Register as a member</a>'),
        ('<a class="btn btn-light" href="#contact">Hire a cleaner</a>', '<a class="btn btn-light" href="uc-cleaning/">Hire a cleaner</a>'),
        ('<a class="logo" href="#top"', '<a class="logo" href="./"'),
        ('<a class="flogo" href="#top">', '<a class="flogo" href="./">'),
        ('href="#register">View full profile</a>', 'href="maid-profile/">View full profile</a>'),
    ]
    for a, b in reps:
        s = s.replace(a, b)
    if 'class="skip"' not in s:
        s = s.replace("<body>\n", '<body>\n<a class="skip" href="#top">Skip to content</a>\n', 1)
    if "assets/js/site.js" not in s:
        s = s.replace("</body>", '<script src="assets/js/site.js"></script>\n</body>', 1)
    # the homepage's own menu script is now in site.js
    s = s.replace('''  // mobile menu
  const btn = document.getElementById('menuBtn'), nav = document.getElementById('mainNav');
  btn.addEventListener('click', () => { const o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', String(o)); });
  nav.addEventListener('click', e => { if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded','false'); } });

''', "")
    f.write_text(s)


def main():
    built = 0
    for path in PAGES:
        if path == "" or path.startswith("faq/"):
            continue
        if path in REDIRECTS:
            redirect_page(path, REDIRECTS[path])
            continue
        build_generic(path, **SPECIAL.get(path, {}))
        built += 1
    for path in PAGES:  # old one-question FAQ URLs jump to the matching answer
        m = re.match(r"faq/([\w-]+)$", path)
        if m:
            prefix = "../../"
            out = SITE / path / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            t = f"{prefix}faq/#faq-{m.group(1)}"
            out.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><title>FAQ</title><meta http-equiv="refresh" content="0; url={t}"></head><body><p><a href="{t}">Read the answer</a></p></body></html>\n')
    patch_home()
    print("built", built, "pages,", len(REDIRECTS), "redirects")
    import make_og   # share cards + Open Graph tags (needs the built pages)
    make_og.main()
    stale = [(fp, a) for fp, a, _ in FIXES if (fp, a) not in FIX_HITS]
    print(f"copy fixes: {len(FIXES) - len(stale)} applied" + (f", {len(stale)} matched nothing:" if stale else ""))
    for fp, a in stale:
        print(f"  {fp or '/'}: {a!r}")


if __name__ == "__main__":
    main()
