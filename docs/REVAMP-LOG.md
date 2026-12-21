# Revamp log

Add the newest entry at the top. Record decisions, page merges and removals, redirects, and design or content updates.

## 2026-12-19: Banner photos, modern hero (v2.7)
- Client feedback: the full-width banner slider looked "too old school".
- Kept the banner imagery but dropped the old graphics. New `hero-*.webp` files are photo-only crops of the 4 client banners: no baked-in text, phone graphics or speech bubbles.
- The hero is now two columns:
  - Left: the headline, intro, Find a helper search and facts.
  - Right: a photo card with 4 tabs (Maid agency, Training, Contract cleaning, Part-time cleaning). Each tab swaps the photo and shows that banner's message as real text with a link. There's no autoplay, and the arrow keys move between tabs.
- Removed the banner slider and its phone crops.

## 2026-12-19: Banners become the hero (v2.6)
- Client request: reuse the banner images in the home hero and redesign the layout to suit.
- The hero now runs, top to bottom:
  1. A full-width blue promotion strip (as on the live site).
  2. The 4 client banners full width with arrows and dots (phone-sized crops on mobile).
  3. A panel with the H1, intro and facts on the left, and the Find a helper search on the right.
- Nothing covers the banners, so their "Call us now 6344 8807" stays visible.
- The training photo collage was removed from the hero; those photos are still used in the Training Centre section.

## 2026-12-19: Lower sections refreshed, footer brand (v2.5)
- Client feedback: put the logo and "United Channel" in the footer, and make every other section look less old.
- Footer: a brand row with the logo on a white tile, "United Channel · Employment Agency Pte Ltd · Since 2007", and the Facebook link.
- Site-wide:
  - Buttons in sentence case (no all-caps).
  - Larger section titles, each with a one-line intro.
  - Card titles in sentence case.
- UC Cleaning: the strip now shows the $18/hr price clearly beside "Hire a cleaner".
- Services: the helper services panel has an intro and a two-column list with dividers.
- Training: numbered steps (01–03) joined by a dashed timeline. The video caption is simplified.
- Latest Maid: compact cards with colour-coded status tags (Fresh, Transfer, Ex-SIN).
- Testimonials: the quotes sit side by side in regular (non-italic) type.
- Blog and Awards: sentence-case links and a simpler awards line.
- Contact: the blue section has the address with a "Get directions" link, the phones and the email.

## 2026-12-19: Hero without template effects (v2.4)
- Client feedback: "enhance further, don't have AI slop".
- Removed the template moves: the pulsing badge, floating bobbing stat cards, the dot-grid glow, the tilted photo, the tick row and the pill buttons with coloured glow.
- Added things specific to United Channel:
  - A working "Find a helper" search (nationality + status). It filters the Latest Maid list and scrolls to it, with a removable nationality tag.
  - Three real training photos with plain captions: infant and patient care, ironing and laundry, elderly care.
  - A plain facts line: licensed since 2007, EA licence numbers and the Katong Shopping Centre unit.
- The promo is a full-width blue strip again (closer to the live site). Corners and buttons match the rest of the site (4–6px).

## 2026-12-19: Modern hero section (v2.3)
- Client feedback: the top of the homepage "looks boring" and should feel slightly more 2026.
- The blue promo bar is replaced by a hero:
  - The promo becomes a pill badge (still editable in the site manager).
  - A real H1, "The No. 1 maid agency in Singapore", in the light + bold blue title style.
  - A short intro, rounded "Search maids" and "Call 6344 8807" buttons, and trust ticks (since 2007, EA licence, own training centre).
  - A rounded training-centre photo with two floating info cards ($18/hr cleaning; trained before deployment).
  - A soft blue glow and dot pattern in the background, and a gentle entrance animation (off when reduced motion is set).
- The banner slider now sits below the hero as a rounded card. The "No. 1" banner moved to the end of the rotation so it doesn't repeat the headline.
- Everything else is unchanged: colours, font, logo, menu and section order.

## 2026-12-19: Minor refresh replaces the signboard concept (v2)
- Client feedback: the signboard design was "too different". The client wants something similar to the current site, with only a minor revamp.
- New `site/home.html` keeps the live site's layout, blue (#5577C1), Open Sans font, logo, menu and section order, plus its real banners and award images.
- Fixed what is broken on the live homepage: the empty "Our Services" section, the empty training-centre photos, the blank maid photos, the testimonials that don't load, and the injected spam text.
- Small improvements: a top bar with the licence numbers and phones, a working banner slider, a services grid with all 12 helper services listed, a play button linking the training video, maid status filters, a tidier footer, and a proper mobile menu.
- The site manager can now switch between "Minor refresh" and "Signboard concept" above the preview.
- Review fixes (v2.1–2.2):
  - The training video plays inline (self-hosted 720p copy).
  - Phone-sized banner crops.
  - The active slider dot is visible, and all dots are 24px tap targets.
  - Call and WhatsApp buttons in the contact strip.
  - "Useful Links", "Testimonial & Gallery" and Facebook restored.
  - SVG chevrons replace the "›" characters.
  - FAQ links to the live FAQ page.
  - White focus ring on blue.
  - Provenance for every image and the video.
  - DESIGN.md rewritten for the refreshed look.
- Open question for the client: text bands use #4766B2 (slightly deeper than the live #5577C1) so white text passes contrast. Switch back if the exact blue is preferred.

## 2026-12-19: Colour back to the original brand blue (v1.2)
- Client decision: use the current website's brand blue (#5577C1, from the logo) instead of red and yellow. The signboard layout stays the same.
- New palette: signboard #3D60B3 (logo blue, slightly deeper so white text is readable) with a #5577C1 glow, sky blue #D3E5F5 page ground, navy ink #141B2B. The aircon stall moved to teal because blue now belongs to the brand.
- Before that, design review fixes (v1.1): helper profiles as queue tickets, self-hosted fonts, a flickering sign power-on, an honest price list (only $18/hr is priced), and mobile spacing fixes. The independent reviewer passed them.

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

## v2.8 — Hero photos rebuilt
Replaced the cyan banner crops (baked-in dots, bubbles, low res) with 1035x690 versions of the client's own training-centre photos: agency=training-3, training=training-2, contract cleaning=training-5, part-time=training-1. A code-based cleanup of the banner crops was tried (OpenCV inpaint + brand duotone) and rejected: it either smeared faces or left the overlays.

## v3 — Younger look
Same layout, content and brand blue. Figtree (self-hosted 400/600/700/800) replaces Open Sans; bold 800 headings instead of light 300; pill buttons, nav and tabs; 20–28px radii; sunny yellow #FFD43B (from the client's training-centre walls) for the promo strip, primary buttons, the headline highlight and the $18 price; navy footer; coloured maid avatars. Detector: no contrast findings.

## v3.1 — Even younger + navigation
Hero is now a rounded brand-blue panel with a rotated yellow "Since 2007" sticker; tilted navy ticker of services under the hero (static under reduced motion); UC Cleaning band in yellow with a navy price badge; tinted service cards; yellow underline on section titles; SVG quote marks; contact panel with rounded top. Navigation: navy top bar, nav links in a soft pill track with a blue active pill, yellow Menu button, mobile menu as a rounded floating card. Service cards now use the clean training-centre photos (no cyan banner crops left).

## v3.2 — Hero cleanup
Headline all white with a yellow underline on "No. 1 maid agency" (replaces navy-on-yellow highlighter); removed the "Since 2007" sticker (duplicated the facts row, clipped the panel edge); ticker straightened.

## v3.3 — One colour tone
Dropped the extra tints (yellow/mint/pink service cards, multicolour avatars, gold quote mark, yellow UC band). Palette is now the blue family (brand blue, soft blue, navy) with yellow only as the accent for buttons, underlines, promo strip and ticker stars.

## v3.4 — Colour harmony
Revert point before this change: git tag revert-point-v3.3 (commit 8c0b632). All neutrals now tinted from the brand blue hue (text #4A5570, muted #646E8A, lines #DFE5F2, soft #EEF2FB); one navy #1C2A52 for top bar, ticker, register band and footer; yellow warmed to #FFC83D.

## v3.5 — Favicon
New icon set drawn in code from the logo's interlocking U and C: favicon.svg (rounded brand-blue tile, white U, yellow C with a blue gap), favicon.ico (16/32/48), favicon-32.png, apple-touch-icon.png (180, full-bleed). Linked from home, CMS shell and the signboard concept; replaces the wide logo.png that was unreadable at tab size.

## v3.6 — Direct demo link + blog/awards rows
The root link now opens the homepage (site/index.html); the CMS shell moved to cms.html; home.html redirects to ./. Blog and Awards no longer share a row with uneven heights: Blog is a full-width row of two horizontal post cards, Awards a full-width soft-blue panel (text left, two award tiles right).

## v4 — Design applied to all 57 pages
Every live page now exists in the preview at its old URL (e.g. /aircon-servicing/chemical-wash/), built by tools/build_pages.py from the live content (text, links and 168 images, re-hosted as WebP; the injected casino spam is filtered out). Shared template: same top bar, nav, footer and contact band as the homepage; blue rounded hero panel with breadcrumb, h1, intro and Call/WhatsApp; article column plus a sticky "Talk to us" card and an "In this section" list. Old page-builder fragments are regrouped into cards, image tiles, galleries, logo walls, tick lists, testimonial cards and CTA buttons. Special layouts: FAQ (one accordion page built from the 12 one-answer FAQ URLs, which now redirect to #faq-N), Contact (form + office, training centre, hours), Services and Guides hubs, Sitemap, maid search (sample data), sample maid profile, login/registration, useful links, awards. Homepage nav and links now point to the real pages; homepage CSS moved to assets/css/site.css.
Redirects: /maid-agency-singapore/ (duplicate of the homepage) and /test-page/ (lorem ipsum) go to the homepage. Forms are preview-only.
Content flags for the client: UC Cleaning page says $20/hour while the homepage promo says from $18/hr; the insurance page lists WhatsApp 8399 0132 (elsewhere 9230 0333); our-partner and google-adwords-services are a web agency's SEM sales copy, not United Channel content.

## v4.1 — Page images tidied
- Two images in a row now sit side by side in a 2-column pair (4:3, same size) instead of stacking at half width (e.g. About Us cafe photos).
- Single small images sit centred in a soft-blue frame; image blocks get more space from the text around them.
- Galleries pick 3, 4 or 5 columns, whichever fills the last row best; on phones an odd last photo spans the full width.
- tools/trim_letterbox.py removed the white bars baked into 43 of the live site's 300x300 gallery thumbnails, and the white canvas around 11 client logos. Client logos now show as an even wall of cards (Recruitments page).

## v4.2 — Mobile pass on every page
- Checked all 67 pages (54 built pages, homepage, FAQ redirects, utility pages) at 360, 390 and 768px with an automated audit (sideways scroll, elements past the screen edge, tap-target size, text size), then reviewed full-page phone screenshots of each.
- Fixed: a raw URL in an FAQ answer pushed the page wider than a 360px phone (long links now wrap); top-bar phone numbers, footer links, contact-detail links, side-menu links and homepage service links are now 44px-tall tap targets on phones; helper tags and labels raised from 12.5px to 13px.
- Layout: an odd last tile in feature-tile grids spans the full width on phones and tablets; tiny 71px decoration icons (Our Partner, Google AdWords pages) show as small icon chips instead of blown-up or framed images.
- Remaining small targets are only links inside sentences, which is normal for body text.

## v4.3 — Maid search grid full width
The maid cards on the search pages were capped at the 72-character reading width meant for text lists, so four cards squeezed into ~70% of the row. The card grid now spans the full content width (names and ages fit on one line).

## v4.4 — Small photos beside their text
Photos that only exist at 350–500px on the live site (UC Cleaning, guide articles, aircon pages) were shown small inside an empty soft-blue frame. They now sit beside the heading and paragraph that follow them (photo ~40%, near its real size so it stays sharp, top-aligned); on phones they stack with the photo on top. The framed style is kept only for images under 300px.

## v4.5 — Titles, descriptions, alt text
- Page titles fixed: Advance Placement Scheme (live title was "Refer to Friend"), Maid Search Results (was a duplicate of Search Maid), Training Centre, Testimonials, Google AdWords Services, Tips & Guides for Employers.
- Meta descriptions: 4 missing ones generated, long ones clipped to ~155 characters (homepage rewritten).
- Images the live site left without alt text now use the page heading (gallery photos) or "Client logo"; hub-card photos stay decorative because the card text describes them.

## v4.6: proofread and copy clean-up (21 Dec 2026)
- Full proofread of all 55 pages. 93 typo and grammar corrections applied at build time from `tools/copy_fixes.py`, e.g. "Ptd Ltd" → "Pte Ltd", "colling" → "cooling", "you an trust", "is not highly discouraged" → "is highly discouraged", and spaces before "?"/"!". The build lists any fix that stops matching.
- Removed: COVID-era "Waiver of SHN Fees" paragraph, a duplicated closing paragraph, a duplicated registration sentence, a self-link on Renewal of Work Permit, the "Why Choose Us?" ribbon graphic.
- Raw URLs used as link text now show the page name.
- "Our Partner" and "Google AdWords Services" (a web agency's sales copy) are no longer linked from menus or the sitemap.
- Wide banners and ads (wider than 2:1, or far from 4:3 in a pair) are shown whole instead of cropped.
- Facts that only the client can confirm (numbers, branches, prices, promotions, claims) are in `docs/CLIENT-QUESTIONS.md`.

## v4.7: Open Graph share previews (21 Dec 2026)
- Every page now has og:* and twitter:* tags (title, description, absolute URL, canonical) and its own 1200×630 share card in `site/assets/og/`: logo, page heading and "Call 6344 8807" on a brand-blue panel, with the page's hero photo beside them.
- `tools/make_og.py` runs at the end of `build_pages.py`. **At launch, change `SITE_URL` in it to https://www.unitedchannel.com.sg/**, because share URLs must be absolute.
- UC Cleaning's description now describes cleaning, not maids.
