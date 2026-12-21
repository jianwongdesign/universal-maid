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
  assets/img/           # client photos (training centre, aircon); provenance in *.json sidecars
PRODUCT.md              # product facts the design must respect
.impeccable/            # design workflow files (direction contract, review captures)
docs/
  site-audit/
    site-inventory.md   # page count, page groups, issues, full table of the 57 pages
    all-urls.csv        # all 137 sitemap URLs (type, url, lastmod), for redirect mapping
  REVAMP-LOG.md         # running log of revamp decisions and updates
```

## Current site at a glance (audited 2026-12-19)

- **57 pages**, 42 blog posts, 4 maid profiles, 12 FAQ entries, 137 indexed URLs in total
- WordPress with All in One SEO; maid profiles look like WooCommerce products

The breakdown and the list of issues are in [docs/site-audit/site-inventory.md](docs/site-audit/site-inventory.md).
