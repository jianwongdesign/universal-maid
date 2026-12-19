# Revamp log

Add the newest entry at the top. Record decisions, page merges and removals, redirects, and design or content updates.

## 2026-12-19: Homepage v1 and site manager preview
- Built the revamped homepage (`site/home.html`) in the "Stall Signboard" direction: a lit red signboard (United Channel · Est. 2007 · #01-23 Katong), with a yellow menu board taken from the training centre's own wall colour. Item 01 "Find a helper" has a working filter.
- Sections: the counter's service list, 5 hiring steps as queue tickets, the training centre with real photos, sample helper profiles, aircon and cleaning as neighbouring stalls, 2 real testimonials, and contact details with licence numbers.
- Built a WordPress-style site manager (`site/index.html`): live text editing of the homepage, desktop/tablet/phone preview, the proposed 14-page structure (from 57), and the audit summary.
- Created the preview link: https://claude.ai/artifact/UrikFPDFSJy7bLRhnTxQq3
- Found injected gambling spam on the live homepage, a sign the site was hacked. Flagged as urgent in the audit.
- Helper profiles on the homepage are sample data. The live build must pull real profiles from the CMS.

### Next steps
- [ ] Client review of the homepage direction
- [ ] Replace sample helper profiles with a real CMS feed
- [ ] Get a vector logo (the current one is a 180px PNG)
- [ ] Design the Find a helper, Services and Training centre pages
- [ ] Clean the hacked live site

## 2026-12-19: Project setup and site audit
- Set up the git repo for the revamp.
- Audited the live site: 57 pages, 42 posts, 137 indexed URLs in total. See `site-audit/site-inventory.md`.
- Grouped the pages for the new site structure and listed 12 issues to fix.

### Next steps
- [ ] Agree on the new sitemap and navigation, including which SEO pages and search pages to merge
- [ ] Build the 301 redirect map from `site-audit/all-urls.csv`
- [ ] Choose the tech stack: stay on WordPress or move to a new build
- [ ] Design the homepage and page templates
