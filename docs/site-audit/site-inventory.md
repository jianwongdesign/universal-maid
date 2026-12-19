# Site inventory: unitedchannel.com.sg

- **Source site:** https://www.unitedchannel.com.sg/
- **Audit date:** 2026-12-19
- **Platform:** WordPress, with the All in One SEO v4.6.6 plugin. Maid profiles use a "product" post type, so the site most likely runs WooCommerce.
- **Method:** I read `sitemap.xml` and its 9 sub-sitemaps, then fetched every page to get its status and live `<title>`. The full URL list is in [`all-urls.csv`](./all-urls.csv).

## Summary

| Content type | Count | Notes |
|---|---:|---|
| **Pages** | **57** | The main revamp scope. All 57 return HTTP 200. |
| Blog posts | 42 | 41 articles plus the `/blog/` index. Maid, domestic-helper and aircon topics. |
| Maid profiles (product) | 4 | `/maid/...`. Last updated in 2020. |
| FAQ entries | 12 | `/faq/1/` to `/faq/92/`. Each answer is a thin page of its own. |
| Post tags | 16 | All about aircon. |
| Categories | 3 | uncategorized, main, aircon |
| Maid-type categories | 2 | fresh, ex-sin |
| FAQ category + archive | 2 | |
| **Total indexed URLs** | **137** | Plus 1 header row in the CSV, so 138 lines. |

## The 57 pages, grouped for the revamp

| Group | Count | Pages |
|---|---:|---|
| Core | 6 | `/`, `/about-us/`, `/services/`, `/contact-us/`, `/faq/`, `/sitemap/` |
| Maid services | 13 | `/recruitments/`, `/new-maid-transfer/`, `/direct-hire-application/`, `/renewal-work-permit/`, `/cancellation-work-permit/`, `/arrangement-medical-check-up/`, `/personal-medical-insurance/`, `/consultation-counselling/`, `/training-center/`, `/overseas-local-training/`, `/housing-services/`, `/holiday-drop-off/`, `/airport-shuttle-service/` |
| Aircon servicing | 5 | `/aircon-servicing/` plus `installation/`, `maintenance-and-repair/`, `chemical-wash/`, `cleaning/` |
| Cleaning | 1 | `/uc-cleaning/` |
| Maid search and portal | 6 | `/search-maid/`, `/maid-search-1/`, `/fdw-search/`, `/maid-profile/`, `/login/`, `/registration/` |
| Trust and social proof | 8 | `/awards/`, `/achievements/`, `/testimonial/`, `/gallery/`, `/gallery/deployment/`, `/gallery/maids-in-training/`, `/our-partner/`, `/facetoface/` (Refer a Friend) |
| SEO landing pages | 12 | `/maid-agency/`, `/maid-agency-singapore/`, `/maid-agency-in-sg/`, `/myanmar-maid/`, `/myanmar-maid-singapore/`, `/myanmar-maid-in-singapore/`, `/myanmar-maids-singapore/`, `/myanmar-maid-promo/`, `/domestic-helper-singapore/`, `/domestic-helpers-singapore/`, `/domestic-helpers-in-singapore/`, `/common-mistakes-in-choosing-a-maid-agency-in-singapore/` |
| Utility and leftovers | 6 | `/useful-link/`, `/tips-tricks/`, `/thank-you-for-your-submission/`, `/coming-soon/`, `/test-page/`, `/google-adwords-services/` |

## Issues to address in the revamp

0. **URGENT, found 2026-12-19: the site has been hacked with SEO spam.** The live homepage contains injected gambling text and links ("Gamstop bypass", a German online-casino list, "Fortune Tiger 777"). Clean the WordPress install (themes, plugins, database, users), patch it and change passwords now, without waiting for the revamp.
1. **Leftover pages are indexed.** `/test-page/`, `/coming-soon/` and `/google-adwords-services/` appear in the sitemap. Remove them or set them to noindex.
2. **Duplicate URLs.** `/myanmar-maid/` is listed as both a page and a blog post. `/faq/` is both a page and the FAQ archive.
3. **Duplicate titles.** `/maid-agency-singapore/` uses the same `<title>` as the homepage.
4. **Overlapping SEO pages.** There are 12 near-duplicate keyword pages, such as `myanmar-maid-singapore` vs `myanmar-maid-in-singapore` vs `myanmar-maids-singapore`. Merge them into a few strong pages and 301-redirect the rest.
5. **Three overlapping maid-search pages.** `/search-maid/`, `/maid-search-1/` and `/fdw-search/` should become one search page.
6. **Duplicate trust pages.** `/awards/` and `/achievements/` overlap, and the "Achievement" menu item links to `/awards/`.
7. **Menu oddities.** A footer link labelled "Services" points to `/airport-shuttle-service/`, and several menu items have empty links.
8. **Typo.** The aircon installation page title says "Sinapore".
9. **Stale content.** About 25 pages have not changed since 2020. The 4 maid profiles and the gallery and awards pages are out of date.
10. **Thin FAQ pages.** Each of the 12 FAQ answers is its own URL. Put them on one FAQ page with `FAQPage` schema.
11. **Server throttling.** Fetching pages quickly returns HTTP 503. Check hosting and caching during the revamp.
12. **Redirects needed.** Every URL removed or merged needs a 301 redirect. Use `all-urls.csv` as the redirect checklist.

## All 57 pages (live status, 2026-12-19)

| # | Path | Page title (live) | Last modified | Status |
|---|---|---|---|---|
| 1 | `/` | Best Maid Agency Singapore \| Domestic Helper Agency \| United Channel Employment Agency | 2025-08-05 | 200 |
| 2 | `/myanmar-maid-in-singapore/` | The Benefits Of Myanmar Maids In Singapore | 2025-06-19 | 200 |
| 3 | `/myanmar-maids-singapore/` | Tips When Interviewing Myanmar Maids In Singapore | 2025-06-19 | 200 |
| 4 | `/domestic-helper-singapore/` | 4 Important Questions To Ask A Prospect Domestic Helper | 2025-06-19 | 200 |
| 5 | `/myanmar-maid-singapore/` | Best Myanmar Maid Agency Singapore | 2025-06-18 | 200 |
| 6 | `/maid-agency-in-sg/` | Common Mistakes To Avoid In Hiring A Maid Agency In Singapore | 2025-06-18 | 200 |
| 7 | `/domestic-helpers-singapore/` | Top 3 Countries To Hire Domestic Helpers In Singapore | 2025-06-18 | 200 |
| 8 | `/common-mistakes-in-choosing-a-maid-agency-in-singapore/` | Common Mistakes In Choosing A Maid Agency In Singapore | 2025-06-18 | 200 |
| 9 | `/uc-cleaning/` | United Channel Cleaning \| Domestic Helpers in Singapore | 2025-03-20 | 200 |
| 10 | `/aircon-servicing/` | Reliable Aircon Servicing \| HVAC Aircon Services Singapore \| Stay Cool with United Channel | 2025-02-19 | 200 |
| 11 | `/aircon-servicing/installation/` | Aircon Installation and Replacement Sinapore \| Expert Air Con installer for HVAC fitting i | 2024-06-20 | 200 |
| 12 | `/aircon-servicing/maintenance-and-repair/` | Aircon Maintenance and Repair Singapore \| AC repair & maintenance services Singapore | 2024-06-20 | 200 |
| 13 | `/aircon-servicing/chemical-wash/` | AC Chemical Wash \| Air Conditioner Chemical Wash in Singapore for all Aircon models | 2024-06-19 | 200 |
| 14 | `/aircon-servicing/cleaning/` | AC Cleaning Services by Top Aircon Cleaners \| No.1 Air Conditioner Cleaning Service in Sin | 2024-06-19 | 200 |
| 15 | `/contact-us/` | Contact Us | 2024-05-23 | 200 |
| 16 | `/myanmar-maid/` | Why You Should Choose Myanmar Maids In Singapore | 2023-02-21 | 200 |
| 17 | `/domestic-helpers-in-singapore/` | What You Need To Know About Hiring Domestic Helpers In Singapore | 2023-02-21 | 200 |
| 18 | `/maid-agency/` | What Are The Reasons To Choose United Channel As Your Maid Agency | 2023-02-21 | 200 |
| 19 | `/training-center/` | Training Center | 2023-02-21 | 200 |
| 20 | `/renewal-work-permit/` | Renew Maid Work Permit \| Renewal Work Permit Singapore | 2023-02-21 | 200 |
| 21 | `/new-maid-transfer/` | New Maid Transfer | 2023-02-20 | 200 |
| 22 | `/arrangement-medical-check-up/` | Myanmar Maid Singapore – Medical Check Up | 2023-02-20 | 200 |
| 23 | `/consultation-counselling/` | Myanmar Maid – Consultation & Counselling | 2023-02-20 | 200 |
| 24 | `/maid-agency-singapore/` | Best Maid Agency Singapore \| Domestic Helper Agency \| United Channel Employment Agency | 2023-02-20 | 200 |
| 25 | `/holiday-drop-off/` | Holiday Drop Off | 2023-02-20 | 200 |
| 26 | `/personal-medical-insurance/` | Domestic Helpers Singapore – Personal Medical Insurance | 2023-02-20 | 200 |
| 27 | `/recruitments/` | Domestic Helpers Singapore – Recruitments | 2023-02-20 | 200 |
| 28 | `/overseas-local-training/` | Domestic Helpers Overseas & Local Training | 2023-02-20 | 200 |
| 29 | `/housing-services/` | Domestic Helper Singapore – Housing Services | 2023-02-20 | 200 |
| 30 | `/direct-hire-application/` | Direct Hire Application | 2023-02-20 | 200 |
| 31 | `/myanmar-maid-promo/` | Myanmar Maid Domestic Helper Agency in Singapore Promo | 2020-12-19 | 200 |
| 32 | `/faq/` | FAQs | 2020-12-19 | 200 |
| 33 | `/achievements/` | Achievements | 2020-12-18 | 200 |
| 34 | `/about-us/` | About Us | 2020-12-18 | 200 |
| 35 | `/useful-link/` | Useful Links | 2020-12-18 | 200 |
| 36 | `/airport-shuttle-service/` | Airport Shuttle Service | 2020-12-04 | 200 |
| 37 | `/maid-search-1/` | Search Maid | 2020-09-27 | 200 |
| 38 | `/registration/` | Registration | 2020-09-25 | 200 |
| 39 | `/test-page/` | test page | 2020-09-22 | 200 |
| 40 | `/login/` | Login | 2020-09-19 | 200 |
| 41 | `/maid-profile/` | Maid Profile | 2020-09-16 | 200 |
| 42 | `/fdw-search/` | FDW Search | 2020-09-14 | 200 |
| 43 | `/coming-soon/` | Coming Soon | 2020-09-13 | 200 |
| 44 | `/awards/` | Domestic Helper Agency – Awards | 2020-09-08 | 200 |
| 45 | `/cancellation-work-permit/` | Myanmar Maids In Singapore – Work Permit Cancellation | 2020-09-07 | 200 |
| 46 | `/gallery/deployment/` | Deployment | 2020-09-07 | 200 |
| 47 | `/testimonial/` | Testimonial | 2020-09-07 | 200 |
| 48 | `/gallery/maids-in-training/` | Maids In Training | 2020-08-12 | 200 |
| 49 | `/our-partner/` | Our Partner | 2020-08-07 | 200 |
| 50 | `/google-adwords-services/` | Google Adword Services | 2020-08-07 | 200 |
| 51 | `/gallery/` | Gallery | 2020-08-07 | 200 |
| 52 | `/facetoface/` | Refer to Friend | 2020-08-07 | 200 |
| 53 | `/sitemap/` | Sitemap | 2020-08-05 | 200 |
| 54 | `/search-maid/` | Search Maid | 2020-08-05 | 200 |
| 55 | `/thank-you-for-your-submission/` | Thank you for your submission | 2020-08-05 | 200 |
| 56 | `/tips-tricks/` | Tips & Tricks | 2020-07-30 | 200 |
| 57 | `/services/` | Services | 2020-07-30 | 200 |
