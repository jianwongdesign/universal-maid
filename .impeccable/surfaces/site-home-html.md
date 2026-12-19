---
version: 1
slug: "site-home-html"
primary_target: "site/home.html"
related_targets: []
---

# Surface brief: homepage (site/home.html)

Scope: homepage of unitedchannel.com.sg as a MINOR revamp of the incumbent live site (refinement, not a new world). Mode: Persuade.
Audience/job: Singapore household choosing a maid agency; actions are calling, WhatsApp, searching maids, registering, or booking cleaning/aircon.
Proof: since 2007, EA licences 07C4306 / 11C4954, own training centre (real photos + video), 2 real testimonials, Singapore Brands 2012/2013 and Asia Pacific Brands Award 2012, Katong address.
Constraints: keep the incumbent identity (white Porto-style layout, #5577C1 blue bands, Open Sans light+bold "Our **Services**" titles, logo top-left, same section order). Fix broken sections; no invented fees, counts or ratings; maid profiles are labelled sample data; no stock faces on real quotes.
Alternative kept: the bolder "Stall Signboard" concept (seed 3bbe981b) at site/concepts/signboard.html, judged too different by the client on 2026-12-19.

## Direction contract

THESIS: The same United Channel site visitors already know, repaired and tidied: nothing broken, nothing spammy, everything readable on a phone. It refuses both a redesign and a cosmetic polish over broken sections.
OWN-WORLD: White ground, #5577C1 brand blue (#4766B2 where white text sits on it), light-blue panels #EAF1FA, light grey #F5F7FA sections, dark footer #1E2329; Open Sans with light + bold mixed section titles in blue; cards with a 3px blue top rule; dashed connector circles for training steps; the client's own cyan promo banners.
STORY: The visitor recognises the agency, sees the current promotion and banners, finds every service, sees the training centre and latest maids, reads real testimonials and awards, then calls or WhatsApps.
FIRST VIEWPORT: Small grey top bar (licences, call, WhatsApp); white header with the logo left and the menu right (active item as a blue pill); full-width blue promo bar "Full Time Maid Promotion!"; full-width banner slider with dots and arrows.
FORM: Refinement of the incumbent live site (no concept roll; the client asked for minimal change after seeing the rolled direction, seed 3bbe981b). Signature: a working banner slider and the restored training-centre steps.
FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Deliberate changes from the live site (cited)
- Top bar with licences, call and WhatsApp: puts the phone numbers in the first viewport, as STORY ends in a call or WhatsApp.
- Maid status chips (All / Fresh / Transfer / Ex-SIN): the live site's Search Maid page already filters by these statuses, and this brings that filter onto the homepage list.
- Maid cards show initials, not photos, with no salary line: the profiles are sample data, and PRODUCT.md bans stock faces and invented fees.
- Testimonials put the title on the left and the quotes on the right, which suits a left-to-right read. The content is unchanged.
- Contact band has Call + WhatsApp buttons instead of "Contact Us Now": a direct action rather than a jump to another page.
- Band blue is #4766B2 where white text sits on it: white text on the live #5577C1 is about 4.4:1, below the 4.5:1 minimum. #5577C1 stays for rules, dots and accents.
- Mobile banners use a 1200x600 left crop of each client banner, so the headline and phone number stay readable at 390px.
- The training video plays inline from a self-hosted 720p copy, because the preview host blocks remote media.
