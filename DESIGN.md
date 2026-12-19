---
name: United Channel Employment Agency
description: The familiar United Channel site, repaired and tidied. A white Porto-style layout with brand-blue bands, Open Sans light-and-bold titles and blue-lidded cards, for a licensed Singapore maid agency (est. 2007).
colors:
  brand-blue: "#5577C1"
  band-blue: "#4766B2"
  band-blue-deep: "#36539A"
  blue-panel: "#EAF1FA"
  section-grey: "#F5F7FA"
  white: "#FFFFFF"
  ink: "#1F2733"
  body-text: "#4A515C"
  muted: "#6A717C"
  hairline: "#E3E7EE"
  dashed-thread: "#B9C6DE"
  nav-grey: "#444444"
  footer: "#1E2329"
  footer-legal: "#171B20"
  footer-text: "#B8C0CB"
  footer-link: "#D8DEE6"
  footer-label: "#8A939F"
  footer-divider: "#2E353D"
typography:
  headline:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "clamp(28px, 3vw, 36px)"
    fontWeight: 300
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  headline-strong:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "clamp(28px, 3vw, 36px)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  promo:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "clamp(24px, 3vw, 34px)"
    fontWeight: 700
    lineHeight: 1.15
  band-heading:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "clamp(22px, 2.4vw, 28px)"
    fontWeight: 700
    lineHeight: 1.2
  card-title:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.02em"
  post-title:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 700
    lineHeight: 1.3
  body:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.7
  body-small:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "14.5px"
    fontWeight: 400
    lineHeight: 1.7
  quote:
    fontFamily: "Open Sans, system-ui, sans-serif"
    fontSize: "15.5px"
    fontWeight: 400
    lineHeight: 1.7
  button:
    fontFamily: "Open Sans, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.04em"
  nav:
    fontFamily: "Open Sans, sans-serif"
    fontSize: "13px"
    fontWeight: 600
  footer-heading:
    fontFamily: "Open Sans, sans-serif"
    fontSize: "13px"
    fontWeight: 700
    letterSpacing: "0.06em"
rounded:
  control: "4px"
  card: "6px"
  pill: "20px"
  circle: "50%"
spacing:
  gutter: "clamp(16px, 4vw, 32px)"
  section: "clamp(48px, 6vw, 80px)"
  container: "1180px"
  grid-gap: "22px"
  card-pad: "18px"
  title-gap: "28px"
components:
  button-light:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: "0 24px"
    height: "46px"
  button-light-hover:
    backgroundColor: "{colors.blue-panel}"
    textColor: "{colors.ink}"
  button-blue:
    backgroundColor: "{colors.band-blue}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: "0 24px"
    height: "46px"
  button-blue-hover:
    backgroundColor: "{colors.band-blue-deep}"
  button-dark:
    backgroundColor: "{colors.footer}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: "0 24px"
    height: "46px"
  nav-link:
    textColor: "{colors.nav-grey}"
    typography: "{typography.nav}"
    rounded: "{rounded.control}"
    padding: "8px 11px"
  nav-link-hover:
    backgroundColor: "{colors.blue-panel}"
    textColor: "{colors.band-blue}"
  nav-link-active:
    backgroundColor: "{colors.band-blue}"
    textColor: "{colors.white}"
  chip:
    backgroundColor: "{colors.white}"
    textColor: "{colors.body-text}"
    rounded: "{rounded.pill}"
    padding: "0 14px"
    height: "40px"
  chip-selected:
    backgroundColor: "{colors.band-blue}"
    textColor: "{colors.white}"
  card-service:
    backgroundColor: "{colors.white}"
    textColor: "{colors.body-text}"
    rounded: "{rounded.card}"
    padding: "18px 18px 20px"
  card-maid:
    backgroundColor: "{colors.white}"
    textColor: "{colors.body-text}"
    rounded: "{rounded.card}"
    padding: "24px 18px 20px"
  promo-bar:
    backgroundColor: "{colors.band-blue}"
    textColor: "{colors.white}"
    typography: "{typography.promo}"
    padding: "18px 0 20px"
  cta-band:
    backgroundColor: "{colors.band-blue}"
    textColor: "{colors.white}"
    rounded: "{rounded.card}"
    padding: "26px clamp(20px, 4vw, 48px)"
  panel-blue:
    backgroundColor: "{colors.blue-panel}"
    rounded: "{rounded.card}"
  step-bubble:
    backgroundColor: "{colors.white}"
    rounded: "{rounded.circle}"
    size: "108px"
    padding: "4px"
  footer:
    backgroundColor: "{colors.footer}"
    textColor: "{colors.footer-text}"
---

# Design System: United Channel Employment Agency

## Overview

**Creative North Star: "The Familiar Shopfront, Swept and Repaired"**

This is the same United Channel website returning visitors already know. It keeps the Porto WordPress layout: a white ground, the logo top-left with a horizontal menu, full-width brand-blue bands, and section titles that pair a light word with a bold word ("Our **Services**"). The refresh repairs and tidies rather than reinvents. Every section works, nothing is spammy, the contrast is fixed, and it reads well on a phone. Changes are measured against the live site. If a returning employer would not recognise the page, it has gone too far.

Density is moderate and orderly, like a practical service brochure. Content sits in a 1180px container on alternating white and pale grey (#F5F7FA) sections. Blue does the structural work: promo bar, CTA bands, contact band, the active menu pill, and a 3px rule across the top of every content card. Depth comes from one soft, cool ambient shadow, never from heavy lifting. The one ornament comes from the incumbent site: training steps drawn as dashed circles joined by dashed threads.

The bolder "Stall Signboard" world (Big Shoulders Display, #3D60B3 fills, backlit signboard and menu-board devices) is archived at `site/concepts/signboard.html` as an alternative. The client judged it too different on 2026-12-19. None of its tokens or rules apply here.

**Key Characteristics:**
- White Porto-style layout, logo left and menu right, with a sticky white header.
- Two blues: #5577C1 for rules and accents, #4766B2 wherever white text sits on blue.
- Open Sans only. Section titles are blue, light (300) with a bold (700) key word.
- Cards use a 1px hairline frame, a 3px brand-blue top rule and a 6px radius.
- Sections alternate between white and #F5F7FA grey, with #EAF1FA reserved for panels and tints.
- A dark #1E2329 footer with chevron-marked quick links and a darker legal strip.

## Colors

A single-accent palette of two closely related blues on white and cool greys, closed by a charcoal footer.

### Primary
- **Brand Blue** (#5577C1): the live site's exact blue. It is used for card top rules, list bullets, footer chevrons, slider dots, the hover border on chips and the focus ring. It never sits behind white text (white on it is 4.38:1).
- **Band Blue** (#4766B2): a slightly deeper #5577C1. It fills everything that carries white text (promo bar, CTA bands, contact band, the active nav pill, selected chips, the blue button) and is also the colour of blue text: section titles, card titles, links. White on it is 5.51:1. On #F5F7FA it is 5.13:1 and on #EAF1FA 4.84:1.
- **Band Blue Deep** (#36539A): the hover state for links and blue buttons.

### Neutral
- **White** (#FFFFFF): the page ground, card faces, the light button and the testimonial title tile.
- **Section Grey** (#F5F7FA): alternate section ground (training centre, top bar, banner slider backdrop, the "Helper services" box).
- **Blue Panel** (#EAF1FA): the testimonial panel, initials avatars, and hover tints on the nav and light button.
- **Ink** (#1F2733): headings, prices, data values, quote text, text on the light button.
- **Body Text** (#4A515C): running copy (7.46:1 on grey).
- **Muted** (#6A717C): dates, notes, dt labels, top-bar text (4.59:1 on grey, its lowest pairing).
- **Hairline** (#E3E7EE): 1px card frames, header and top-bar borders, the blog meta divider.
- **Dashed Thread** (#B9C6DE): the dashed circles and connectors of the training steps. It is decorative only and never carries text.
- **Nav Grey** (#444444): menu link text at rest.
- **Footer** (#1E2329), **Footer Legal** (#171B20): the footer ground and the darker legal strip below it. Footer also fills the dark (WhatsApp) button.
- **Footer Text** (#B8C0CB), **Footer Link** (#D8DEE6), **Footer Label** (#8A939F), **Footer Divider** (#2E353D): body text, links, labels and the rules between quick-link rows on the footer ground. All clear 5:1.

### Named Rules
**The Two Blues Rule.** #5577C1 is for lines, dots, markers and focus. #4766B2 is for fills under white text and for blue type. Never put white text on #5577C1.

**The Alternating Ground Rule.** Sections alternate between white and #F5F7FA. #EAF1FA marks a panel or a hover tint, never a whole section.

## Typography

**Display Font:** Open Sans (self-hosted variable, 300 to 800, with system-ui fallback)
**Body Font:** Open Sans
**Label Font:** Open Sans, uppercase at 700 for buttons, card titles and footer headings

**Character:** One friendly, neutral humanist sans carries everything, as it does on the live site. Hierarchy comes from the contrast between weight 300 and weight 700 and from blue colour, not from a second face.

### Hierarchy
- **Section title** (300 with 700 key word, clamp(28px, 3vw, 36px), 1.2, -0.01em, Band Blue): one per section, in the form "Our **Services**", "**Dedicated** Training Centre", "**Latest** Blog".
- **Promo** (700, clamp(24px, 3vw, 34px), 1.15, white on Band Blue): the promotion headline in the promo bar. Supporting line clamp(16px, 1.6vw, 20px), with "Free" set in bold.
- **Band heading** (700, clamp(22px, 2.4vw, 28px), white): the contact band heading. CTA band copy is 400 at clamp(17px, 1.7vw, 20px)/1.45, max 60ch, with the offer in bold.
- **Testimonial title** (700, clamp(26px, 2.6vw, 32px)) over a light subline (300, clamp(22px, 2.2vw, 28px)), both Band Blue.
- **Card title** (700, 16px, uppercase, 0.02em, Band Blue). Maid names use 15px.
- **Post title** (700, 17px, 1.3, Ink).
- **Body** (400, 16px, 1.7, Body Text; 15.5px under 560px). Inside cards, steps and lists: 14.5px.
- **Quote** (400 italic, 15.5px, Ink), attributed in 700 14px Band Blue with the role in Muted.
- **Button** (700, 14px, line-height 1, uppercase, 0.04em).
- **Nav** (600, 13px; 15px in the mobile drawer). **Top bar** 13px. **Footer heading** (700, 13px, uppercase, 0.06em, white).

### Named Rules
**The Light-Bold Title Rule.** A section is introduced by one blue title line that mixes weight 300 and weight 700. Nothing is stacked above it. Use no eyebrow, kicker or numbered label.

**The One Face Rule.** Open Sans only. Contrast comes from weight (300, 600, 700), case and blue.

## Layout

The page is a single column of full-width sections. Content is centred in a container 1180px wide with gutters of clamp(16px, 4vw, 32px). Sections pad clamp(48px, 6vw, 80px) vertically. Sections that continue a theme (testimonials, blog and awards) drop their top padding. Titles sit 22 to 30px above their grid.

Section order is fixed by the incumbent site: top bar, sticky header, promo bar, banner slider, UC Cleaning CTA band, Our Services (with the "Helper services" box), Dedicated Training Centre, Our Latest Maid (with chips and the register band), Testimonials, Latest Blog + Awards, contact band, footer.

Grids use `minmax(0,1fr)` columns with a 22px gap. Services and maids are four columns, two at 1080px or below, and one at 560px or below. The training centre, blog/awards and testimonials are two columns, stacking at 860px or below. The footer is a 1.2fr / 1fr / 1.2fr grid that stacks at 860px. The "Helper services" list goes from three columns to two (860px) to one (560px). At 1080px or below, the menu collapses into a "Menu" button that opens a full-width drawer under the header. Banners are 1920:600 and switch to dedicated 2:1 mobile crops at 560px or below.

## Elevation & Depth

The page is mostly flat. Hierarchy comes from the alternating section ground and hairline frames. On top of that, a single cool ambient shadow family (navy at low alpha, rgba(20,30,60,...)) separates cards, and it deepens slightly on hover.

### Shadow Vocabulary
- **Resting card** (`box-shadow: 0 2px 10px rgba(20,30,60,.05)`): service and maid cards, step text boxes, quote cards.
- **Card hover** (`box-shadow: 0 10px 24px rgba(20,30,60,.10)` with `translateY(-2px)`): service cards only.
- **Header** (`box-shadow: 0 2px 10px rgba(20,30,60,.04)`): the sticky header over its hairline.
- **Light button** (`box-shadow: 0 2px 8px rgba(20,30,60,.18)`): lifts the white button off a blue band.
- **Media** (`box-shadow: 0 6px 20px rgba(20,30,60,.15)`): the training video frame.
- **Drawer** (`box-shadow: 0 10px 20px rgba(20,30,60,.08)`): the mobile nav drawer.

### Named Rules
**The Soft Lift Rule.** Shadows are blurred, cool and low-alpha, and only lift what sits on its own (cards, buttons on bands, media). Never use hard offset shadows or coloured glows.

## Shapes

Corners are gently rounded and consistent: 4px on controls (buttons, nav pills, the menu button, blog images, the testimonial title tile) and 6px on containers (cards, bands, panels, the video, award frames). Chips are full pills (20px). Avatars, slider dots, slider arrows and training photos are true circles. Frames are 1px #E3E7EE hairlines. A content card adds a 3px #5577C1 top rule. Dashed strokes appear only in the training-step sequence (2px dashed #B9C6DE) and in the empty-state placeholder (1px dashed hairline).

**The Blue Lid Rule.** Every content card (service, maid) has a 1px hairline frame, a 3px #5577C1 top border and a 6px radius. Do not apply the lid to bands, panels or quotes.

**The Dashed Thread Rule.** A sequence that happens in stages, like the training steps, is drawn as circular photos in 2px dashed #B9C6DE rings, each joined by a dashed line to a white text box. Keep the device for process sequences.

## Components

### Buttons
- **Shape:** gently rounded (4px), 46px minimum height, 0 24px padding, 700 14px uppercase at 0.04em.
- **Light:** white with Ink text and the light-button shadow. It is the action on blue bands ("Hire now", "Register now", "Call 6344 8807"). On hover it turns #EAF1FA and rises 1px.
- **Blue:** #4766B2 with white text. On hover it turns #36539A.
- **Dark:** #1E2329 with white text. It is the WhatsApp action beside a light button, and turns #000 on hover.
- **Focus:** a 3px #5577C1 outline at a 2px offset, sitewide. Under 560px, buttons in bands go full width.

### Chips
- **Style:** a white pill (20px radius, 40px minimum height, 0 14px), 1px hairline border, 600 13.5px Body Text.
- **State:** on hover the border is #5577C1 and the text #4766B2. When selected (`aria-pressed=true`) the fill and border are #4766B2 and the text is white. Chips are filters only (All / Fresh / Transfer / Ex-SIN).

### Cards / Containers
- **Service card:** white, with the Blue Lid, a 4:3 photo flush at the top, then an 18px body. It contains an uppercase blue title, a 14.5px description, an optional Ink price, and a bold "more" link with a masked chevron pushed to the bottom. On hover it lifts 2px.
- **Maid card:** white, centred, with the Blue Lid. It shows a 96px initials avatar (#EAF1FA with Band Blue text, 700 30px), an uppercase name, and a centred dl (Muted labels, 600 Ink values). Initials stand in for photos while profiles are sample data.
- **Helper services box:** #F5F7FA, 6px radius, with a 6px #5577C1 dot before each link.
- **Testimonial panel:** #EAF1FA, 6px radius. A white title tile, right-aligned on desktop, sits beside stacked white quote cards with the resting shadow.
- **Blog post:** no frame. A 4:3 image (4px radius), an Ink title that turns blue on hover, and a meta row above a hairline with the date and an uppercase "Read more".
- **Award figure:** a 1px hairline frame, 6px radius, 16px padding, with a centred image and a Muted caption.

### Navigation
- **Top bar:** #F5F7FA with a hairline bottom border, in 13px Muted. Licences sit left and call/WhatsApp right, with numbers in 600 Ink.
- **Header:** white and sticky with a hairline border and the header shadow, 78px minimum height, and the logo at 58px (50px on mobile).
- **Links:** 600 13px #444 with 8px 11px padding and a 4px radius. Hover gives #EAF1FA with Band Blue text. The current page is a #4766B2 pill with white text.
- **Mobile (≤1080px):** a bordered "Menu" button (44px tall, with an SVG hamburger) opens a white full-width drawer. Its links are 15px with 12px padding.

### Promo bar and CTA bands
- **Promo bar:** a full-width #4766B2 band under the header, carrying the promotion in Promo type.
- **CTA band:** a #4766B2 band with a 6px radius inside the container. Copy sits left and a light button right, wrapping on small screens. It is used for the UC Cleaning offer and the member-register prompt.
- **Contact band:** a full-width #4766B2 band before the footer with a white heading, a light Call button and a dark WhatsApp button.

### Banner slider
This is a native horizontal scroll-snap track of the client's own banners. Its 12px dot controls are #4766B2 with a ring when current. There are 44px white circular arrows on desktop. It autoplays every 6s and pauses on hover, focus or touch and under reduced motion. Under 560px the arrows hide and the dots move below the image as outlined #5577C1 dots.

### Training steps (signature)
This is an ordered list of three steps. Each has a 108px circular photo (84px on mobile) in a 2px dashed #B9C6DE ring on white with 4px padding, joined by a 2px dashed connector to a white text box (1px hairline, 6px radius, resting shadow, 16px 18px padding, bold Ink lead-in). Beside it is the training video in a 6px-radius frame with the media shadow and a white caption bar.

### Footer
The footer is #1E2329 in three columns: about with licences and Facebook, Quick Links, and Contact. Headings are 700 13px uppercase white. Quick links are rows separated by #2E353D rules, each preceded by a 9px #5577C1 masked chevron. Contact is a dl with #8A939F labels and #D8DEE6 values. A #171B20 legal strip in 13px #8A939F closes the page.

## Do's and Don'ts

### Do:
- **Do** fill every blue surface that carries white text with #4766B2, and keep #5577C1 for rules, dots, bullets, chevrons and focus rings.
- **Do** introduce each section with one blue Open Sans title that mixes 300 and 700 ("Our **Services**").
- **Do** give content cards the Blue Lid: a 1px #E3E7EE frame, a 3px #5577C1 top border and a 6px radius.
- **Do** alternate section grounds between white and #F5F7FA, and keep #EAF1FA for panels, avatars and hover tints.
- **Do** keep the incumbent section order, the logo top-left with a horizontal menu, and the active menu item as a #4766B2 pill.
- **Do** use the soft navy shadow family (rgba(20,30,60,.05) at rest, .10 on hover) for any lifted card.
- **Do** draw stage-by-stage processes with the dashed-circle steps (2px dashed #B9C6DE).
- **Do** keep tap targets at least 40px (chips) and 46px (buttons), and keep phone and WhatsApp actions in the top bar and the contact band.

### Don't:
- **Don't** put white text on #5577C1. It is 4.38:1, below AA.
- **Don't** stack an eyebrow, kicker or numbered label above a section title.
- **Don't** add a second typeface. Big Shoulders Display and Atkinson Hyperlegible belong to the archived signboard concept only.
- **Don't** reintroduce the signboard concept's devices (#3D60B3 fills, backlit signboards, menu-board rows, queue tickets) on production pages.
- **Don't** use hard offset shadows, coloured glows or neon effects.
- **Don't** attach stock faces to real testimonials, or show photos on sample maid profiles. Use initials avatars until real data is wired.
- **Don't** invent fees, placement counts, ratings or review scores in any component.
