---
name: United Channel Employment Agency
description: Katong's lit stall signboard and numbered menu board for a licensed maid agency, est. 2007.
colors:
  brand: "#3D60B3"
  brand-deep: "#233E80"
  brand-glow: "#5577C1"
  sky: "#D3E5F5"
  sky-deep: "#A9CBEA"
  ink: "#141B2B"
  ink-soft: "#3E4A60"
  white: "#FCFDFF"
  teal: "#0E6E7A"
  green: "#0D6B4C"
  note-on-ink: "#C3CDDD"
  lede-on-ink: "#E2E8F2"
  caption-on-brand: "#DCE6F6"
typography:
  display:
    fontFamily: "Big Shoulders Display, Arial Narrow, sans-serif"
    fontSize: "clamp(60px, 10.2vw, 152px)"
    fontWeight: 900
    lineHeight: 0.84
    letterSpacing: "-0.005em"
  headline:
    fontFamily: "Big Shoulders Display, Arial Narrow, sans-serif"
    fontSize: "clamp(40px, 5vw, 72px)"
    fontWeight: 900
    lineHeight: 0.92
    letterSpacing: "-0.005em"
  title:
    fontFamily: "Big Shoulders Display, Arial Narrow, sans-serif"
    fontSize: "clamp(36px, 3.6vw, 52px)"
    fontWeight: 900
    lineHeight: 0.95
    letterSpacing: "0.005em"
  numeral:
    fontFamily: "Big Shoulders Display, Arial Narrow, sans-serif"
    fontWeight: 800
    letterSpacing: "0.01em"
    fontFeature: "tnum"
  body:
    fontFamily: "Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1.3
  button:
    fontFamily: "Big Shoulders Display, Arial Narrow, sans-serif"
    fontSize: "21px"
    fontWeight: 900
    letterSpacing: "0.04em"
rounded:
  tag: "3px"
  control: "4px"
  card: "6px"
  pill: "22px"
  round: "50%"
spacing:
  gutter: "clamp(16px, 4vw, 56px)"
  container: "1320px"
  grid-gap: "14px"
  section: "clamp(56px, 7vw, 96px)"
  block: "clamp(28px, 4vw, 44px)"
components:
  button-primary:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.sky}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    height: "48px"
    padding: "0 22px"
  button-sky:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    height: "48px"
    padding: "0 22px"
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.sky}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    height: "48px"
    padding: "0 22px"
  select-field:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "48px"
    padding: "0 36px 0 12px"
  chip:
    textColor: "{colors.white}"
    rounded: "{rounded.pill}"
    height: "44px"
    padding: "0 16px"
  chip-selected:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    height: "44px"
    padding: "0 16px"
  queue-ticket:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "18px 18px 20px"
  queue-ticket-lock:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "18px 18px 20px"
  unit-plate:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.tag}"
    padding: "10px 14px 9px"
  est-roundel:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.brand}"
    rounded: "{rounded.round}"
    width: "clamp(112px, 11vw, 150px)"
  menu-code:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.sky}"
    rounded: "{rounded.round}"
    height: "46px"
  sticker:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.white}"
    rounded: "{rounded.card}"
    padding: "16px 18px"
  stall-sign-aircon:
    backgroundColor: "{colors.teal}"
    textColor: "{colors.white}"
    rounded: "{rounded.card}"
    padding: "22px 28px 18px"
  stall-sign-cleaning:
    backgroundColor: "{colors.green}"
    textColor: "{colors.white}"
    rounded: "{rounded.card}"
    padding: "22px 28px 18px"
---


# Design System: United Channel Employment Agency

## Overview

**Creative North Star: "The Stall Signboard"**

United Channel is drawn as Katong's most trusted stall: a blue lightbox signboard with pale sky vinyl lettering across the top, and below it a sky-blue menu board where every service is a numbered item. The blue is the agency's own: the live site's brand blue (#5577C1) burns at the centre of the lightbox, and a deeper cut of the logo blue (#3D60B3) carries every flat fill so white and sky lettering stay legible on it. The page is a shopfront you read from the five-foot way, not a stock-photo hero over service cards. Every fact that a household checks before trusting an agency (licence numbers, the unit number, the phone lines, the year it opened) is set as a big tabular numeral on a ruled line, the way a stall prints its prices.

The world is bold in colour and calm in structure. Brand blue, sky and near-black navy blocks alternate section by section; inside each block there is one calm column or a plain grid, generous 17px body type, and large tap targets for older employers. The MOM process is told with queue-ticket stubs (take a number, the counter handles the rest). Aircon and cleaning are neighbouring stalls with their own teal and green signboards, clearly secondary to the agency.

Depth is physical and soft: lit acrylic, paper tickets, enamel plates, a sticker slapped on the board. Nothing casts a hard graphic offset shadow. The single moment of motion is the signboard striking on, once.

**Key Characteristics:**
- Brand-blue lightbox signboard header with sky condensed lettering, Est. roundel and unit plate.
- Sky menu-board field as the default page ground, navy ink, cool lightbox white for paper.
- Numbered menu rows; numerals everywhere are tabular display figures on ruled lines.
- Queue-ticket stubs with a punched notch for steps and helper profiles.
- Teal and green neighbouring stalls for aircon and cleaning.
- One power-on flicker; otherwise still.

## Colors

The agency's own blue palette set as a hawker stall: brand blue and pale sky carry the identity, navy ink grounds it, and two neighbouring-stall colours mark the sister services.

### Primary
- **Signboard Blue** (#3D60B3): the lightbox face, primary buttons, menu item codes, ticket numerals, fact labels, the Est. year, the promo sticker and the testimonials band. A deeper cut of the logo blue, chosen so sky and white lettering pass contrast on it (sky 4.6:1, white 5.9:1).
- **Lightbox Frame Blue** (#233E80): the signboard's inner frame ring and the tint of brand-cast shadows under buttons and the sticker.
- **Backlight Blue** (#5577C1): the live site's exact brand blue, used only as the bright centre of the lightbox's radial backlight; never a flat fill and never behind text.

### Secondary
- **Sky Vinyl** (#D3E5F5): the menu-board ground, signboard lettering, the Est. roundel, display titles on dark bands, button lettering, tags, the selected chip and the locked ticket.
- **Deep Sky** (#A9CBEA): reserved darker sky for sky-on-sky separation; defined in the build but not yet used on the homepage.

### Tertiary
- **Aircon Stall Teal** (#0E6E7A, backlight #127C89): the aircon servicing stall only. Teal rather than blue, because blue belongs to the agency.
- **Cleaning Stall Green** (#0D6B4C, backlight #0F7552): the UC Cleaning stall only.

### Neutral
- **Counter Ink** (#141B2B): body text, rules, borders, the licence strip and the dark queue, helpers and visit bands.
- **Menu Ink Soft** (#3E4A60): secondary text on sky and white (ledes, row descriptions, dotted leaders, ticket "No.").
- **Lightbox White** (#FCFDFF): paper surfaces (tickets, signature tile, photo frames, unit plate) and body text on brand and ink.
- **Note Grey** (#C3CDDD): small notes, sample-data labels, legal line and fact qualifiers on ink; the dashed empty-state border.
- **Lede Mist** (#E2E8F2): section ledes on ink bands.
- **Caption Mist** (#DCE6F6): the testimonial attribution detail on the brand band.

### Named Rules
**The Stall Colour Rule.** Teal and green belong to their stalls. They never appear on agency surfaces, and the agency's blue never fills a sister-service stall.

**The Backlight Only Rule.** Backlight Blue (#5577C1) is light, not paint. It glows at the lightbox centre and nowhere else; flat fills behind text use Signboard Blue.

**The Band Rhythm Rule.** Full-width sections alternate solid grounds (sky, ink, sky, ink, sky, brand, ink below the brand signboard). Two adjacent sections never share a ground.

## Typography

**Display Font:** Big Shoulders Display, self-hosted variable 700–900 (with Arial Narrow, sans-serif)
**Body Font:** Atkinson Hyperlegible, self-hosted 400, 700 and 400 italic (with system-ui, sans-serif)

**Character:** A heavy condensed signwriter's face for everything painted on the stall, paired with a body face designed for low-vision legibility, because many readers are older employers.

### Hierarchy
- **Display** (900, clamp(60px, 10.2vw, 152px), line-height 0.84, uppercase): the signboard name only.
- **Headline** (900, clamp(40px, 5vw, 72px), line-height 0.92, uppercase): one per section, often a short sentence ("Take a number.").
- **Title** (900, clamp(36px, 3.6vw, 52px), line-height 0.95, uppercase): the signature menu tile and stall signs; helper names at 30px.
- **Numeral** (800, tabular figures, 0.01em): licence numbers, unit plate, phone lines, ticket numbers, prices, Est. year. Size follows context (16px in the strip up to 64px for the cleaning price).
- **Body** (400, 17px, line-height 1.55; 16px under 640px): ledes capped near 52–60ch, notes near 70ch.
- **Label** (700, 13–14px, sentence case): form labels, ticket "who" tags, skill and status tags.
- **Button / Nav** (Big Shoulders 900 at 21px, 0.04em, uppercase for buttons; 800 at 20px, 0.03em, uppercase for the nav rail).

### Named Rules
**The Printed Price Rule.** Every number a visitor might act on (licence, unit, phone, year, price, step) is set in the display face with tabular figures, never in body type.

**The Flat Vinyl Rule.** Lettering is cut vinyl: flat colour on its ground. The signboard name may carry one soft blurred drop (0 8px 20px rgba(10,25,60,.4)) from the lightbox; no zero-offset glow, and no stacked, extruded or multi-layer text-shadow.

**The Heading Stands Alone Rule.** Headings carry no kicker or eyebrow label above them. A section is announced by its own headline; numbering lives in menu codes and ticket stubs, not in labels.

## Layout

One centred container (max 1320px) with a fluid gutter of clamp(16px, 4vw, 56px). Sections are full-bleed colour bands with vertical padding of clamp(56px, 7vw, 96px); inner blocks are spaced by clamp(28px, 4vw, 44px). The signboard sits at the top as a full-width band (name left, Est. roundel and unit plate right, nav on its bottom rail), preceded by a thin ink licence-and-phone strip.

Grids are simple and stated: the menu board is 1.25fr / 1fr (signature tile left, numbered rows right); tickets run five across, helpers three across, stalls and testimonials two across, with a 14px ticket gap. The training reel is a horizontal scroll-snap strip that bleeds to the viewport edge, aligned to the container's inner edge.

Breakpoints: at 1080px tickets drop to three and helpers to two; at 900px every two-column grid stacks to one, the signboard name breaks to two lines and the roundel moves above it; at 640px tickets and helpers stack to one column, the find form stacks with a full-width button, and the nav CTA takes its own full-width row.

## Elevation & Depth

Depth is soft and physical: objects sit on the board because light falls on them, not because they are graphically offset. Shadows are always blurred and tinted toward their ground (navy-blue on sky and brand, black on ink). The signboard and stall signs get depth from inset frame rings and a radial backlight with a faint acrylic sheen, not from drop shadows.

### Shadow Vocabulary
- **Board frame** (`box-shadow: inset 0 0 0 10px #233E80, inset 0 0 0 12px #0f1d42`): the signboard's metal frame. Stall signs use the same idea at 6px/8px in translucent black.
- **Paper on board** (`box-shadow: 0 14px 30px rgba(20,45,100,.28)`): the signature tile on the sky board; stalls use 0 14px 28px at .25.
- **Brand-cast lift** (`box-shadow: 0 6px 14px rgba(35,62,128,.32)`): primary buttons; 0 10px 20px on hover, 0 3px 8px on press. The sticker uses 0 10px 22px at .3.
- **Plate** (`box-shadow: 0 6px 14px rgba(10,25,60,.35)`): unit plate on the signboard; the roundel uses 0 10px 24px at .4 under its double ring; 0 8px 18px rgba(0,0,0,.4) for the plate on ink.

### Named Rules
**The Soft Light Rule.** Every shadow has blur. Zero-blur offset shadows (hard graphic drop shadows) are not part of this world. The roundel's zero-blur rings are spread outlines, not offsets.

## Shapes

Corners are small and practical: 3px for plates and tags, 4px for controls, 6px for tickets, tiles, stalls and the sticker. Circles are reserved for objects that are round in a real stall: the Est. roundel, menu item codes and the reel arrows. Chips use a 22px pill. Borders are heavy ink (2–3px) on paper surfaces and controls; rules are 3px ink at the top of a list and 1.5px ink rules between rows. The queue ticket's punched notch (a 9px circle masked from both edges at the stub line) is the signature silhouette. The sticker is the only rotated object (-1.2deg).

## Components

### Buttons
Painted, chunky and unmistakable.
- **Shape:** small radius (4px), 48px tall, 0 22px padding.
- **Primary:** Signboard Blue with sky uppercase display lettering and a brand-cast lift.
- **Sky / Ink variants:** sky with ink text on ink bands; ink with sky text where blue would clash.
- **Hover / Focus:** lift 1px with a deeper soft shadow; press drops 1px. Focus is a 3px ink outline offset 3px (sky on brand and ink grounds). Transitions 150ms on cubic-bezier(.16,1,.3,1), removed under reduced motion.

### Chips
- **Style:** 44px pill, 2px white border, transparent on ink, 700 15px body type.
- **State:** pressed chips fill Sky Vinyl with ink text; hover tints sky at 18%. Used as a status filter group with aria-pressed.

### Cards / Containers
- **Signature menu tile:** Lightbox White, 3px ink border, 6px radius, paper-on-board shadow; a cropped training photo with an ink caption tab, a blue round menu code (01) beside the title, then the find form.
- **Stalls:** teal or green body with a lit stall sign on top (radial backlight, inset frame rings, sheen), photo or a big sky tabular price, and a ruled white list.

### Inputs / Fields
- **Style:** native selects restyled on sky with a 2px ink border, 4px radius, 48px height and an inline SVG chevron; labels in 700 14px above.
- **Focus:** the global 3px ink outline. Hover lightens the sky to #E3EEFA.

### Navigation
The nav rail is the signboard's bottom edge: a 2px translucent sky rule, then uppercase 800 display links in Lightbox White that turn sky on hover, with the "Find a helper" CTA right-aligned as a sky block (white with blue text on hover). Under 640px links tighten to 17px and the CTA takes a full-width row. The thin ink licence strip above carries licence numbers and call/WhatsApp in sky numerals.

### Signboard
Full-width blue lightbox: frame rings, radial backlight (Backlight Blue centre through Signboard Blue to #2E4E9E at the edge), a faint top sheen, the name in sky display type with one soft drop, a white tagline with sky emphasis, the sky Est. roundel (double ring) with a blue year, and the white unit plate with a blue numeral. On load it strikes on once: a 1.1s stepped flicker of brightness and lettering colour, skipped entirely under prefers-reduced-motion.

### Menu-board rows
An ordered list under a 3px ink rule: blue two-digit display code, bold item name, a soft description line below, 1.5px ink rules between rows. A dotted leader and price appear only on rows that actually carry a price; unpriced rows have no leader.

### Queue tickets
White paper stubs (6px radius, notched at the stub line) headed by a "No." label and a large blue tabular numeral above a dashed tear line (#9FB3CC); title, short text and a sky "who" tag below. The step after which a hire is fixed is a sky locked ticket with an ink tag. Helper profiles reuse the stub: ticket number, status tag, name in display type, a nationality/age definition list, care tags and an "Ask about" link.

### Sticker
A blue promo sticker on the sky board: sky uppercase title, white text, an SVG starburst seal in sky, rotated -1.2deg with a brand-cast shadow.

### Fact lines
Ruled lists for facts and contacts: 3px top rule (ink on sky, sky on ink), 1.5px rules between lines, the fact as a display numeral or blue uppercase label, the qualifier small and muted to the right or beside it.

### Utility: CMS shell
site/index.html is a WordPress-style admin shell (grey admin chrome, its own neutral tokens) that frames the homepage in an iframe for review and live text edits. It is a tool surface, not part of this world; do not carry its styling onto public pages.

## Do's and Don'ts

### Do:
- **Do** set every licence, unit, phone, year, step and price in Big Shoulders Display with tabular figures on a ruled line.
- **Do** alternate full-width solid grounds between sections (sky, ink, brand) and keep each section to one calm column or a plain grid.
- **Do** number services as menu rows with blue two-digit codes, and show a dotted leader only when that row carries a real price.
- **Do** use queue-ticket stubs ("No." plus a numeral) for sequential steps and for helper profiles.
- **Do** keep teal for the aircon stall and green for the cleaning stall only.
- **Do** use Signboard Blue (#3D60B3) for any fill behind text; keep the live-site blue (#5577C1) as backlight only.
- **Do** label any helper profile that is not a real live listing as sample data, visibly, next to the profiles.
- **Do** keep body text at 17px (16px on small screens) and tap targets at least 44px.

### Don't:
- **Don't** price helpers. Helper tickets carry status, nationality, age, experience and care skills; never a salary, fee or price.
- **Don't** use zero-blur offset shadows; every shadow is soft and tinted to its ground.
- **Don't** put kicker or eyebrow labels above headings.
- **Don't** put a zero-offset glow, stacked or extruded text-shadow on lettering; vinyl stays flat.
- **Don't** fill a sister-service stall in agency blue, or put teal or green on agency surfaces.
- **Don't** add motion beyond the one signboard power-on, and never run it under reduced motion.
- **Don't** invent placement counts, ratings, review scores or fee amounts to fill a ruled fact line.
