# Universal Maid: website revamp

A revamp of the United Channel maid agency website, https://www.unitedchannel.com.sg/.

## Preview link

- **Revamp preview (GitHub Pages, rebuilt on every push to `main`):**
  - Homepage (demo link): https://jianwongdesign.github.io/universal-maid/
  - Site manager (CMS demo): https://jianwongdesign.github.io/universal-maid/cms.html
  - Signboard concept (alternative): https://jianwongdesign.github.io/universal-maid/concepts/signboard.html
- The preview is hidden from search engines (`noindex` and `robots.txt`), but anyone with the link can open it.
- An older copy also exists as a private Claude artifact: https://claude.ai/artifact/UrikFPDFSJy7bLRhnTxQq3
- **Run locally:** `cd site && python3 -m http.server 8765`, then open http://127.0.0.1:8765/

## Structure

```
site/
  index.html            # revamped homepage (the demo link opens this)
  cms.html              # WordPress-style site manager: edit homepage text live, page plan, audit
  home.html             # redirect to ./ for old links
  <page-path>/index.html  # all other live pages, same URLs as the old site (built, do not hand-edit)
  assets/css/site.css   # shared styles for every page
  assets/js/site.js     # shared menu + preview-form behaviour
  assets/img/           # client photos (training centre, aircon); provenance in *.json sidecars
  assets/img/live/      # images copied from the live pages (WebP, max 1400px); sources in content/images.json
content/
  pages.json            # text, links and images extracted from the 57 live pages + 12 FAQ answers
  images.json           # live image URL -> local WebP file
tools/
  extract_live.py       # saved live HTML -> content/pages.json (drops the injected spam)
  build_pages.py        # content/pages.json -> site/<path>/index.html; also patches homepage nav/footer links
  trim_letterbox.py     # crops white bars/canvas baked into live thumbnails and logos (rerun-safe)
  copy_fixes.py         # typo/grammar corrections applied on top of the live-site text at build time
  make_og.py            # share cards + Open Graph tags; set SITE_URL to the live domain at launch
PRODUCT.md              # product facts the design must respect
.impeccable/            # design workflow files (direction contract, review captures)
docs/
  site-audit/
    site-inventory.md   # page count, page groups, issues, full table of the 57 pages
    all-urls.csv        # all 137 sitemap URLs (type, url, lastmod), for redirect mapping
  REVAMP-LOG.md         # running log of revamp decisions and updates
```

## Rebuilding the pages

```
python tools/build_pages.py   # needs beautifulsoup4 + lxml only for extract_live.py
```

## Current site at a glance (audited 2026-12-19)

- **57 pages**, 42 blog posts, 4 maid profiles, 12 FAQ entries, 137 indexed URLs in total
- WordPress with All in One SEO; maid profiles look like WooCommerce products

The breakdown and the list of issues are in [docs/site-audit/site-inventory.md](docs/site-audit/site-inventory.md).
