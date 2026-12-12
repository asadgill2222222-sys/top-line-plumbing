# Top Line Plumbing Services

Al Rashidiya 1, Ajman

## Brand idea

“Set true” describes the straight pipes, clean joints and centred level bubble. The brushed brass lines pick up the fittings in the photographs. Alabaster and stone keep the pages light, with obsidian behind the menu, contact actions and final band.

## Palette

### Warm Obsidian, Alabaster, Stone & Brushed Brass

| Colour | CSS token | Hex | RGB | Use |
|---|---|---|---|---|
| Obsidian | `--obsidian` | #181715 | 24, 23, 21 | Menu, closing band, primary and floating buttons, handwheels, favicon, the header fade |
| Charcoal | `--ink` | #23211E | 35, 33, 30 | Headings, body copy and links |
| Soft ink | `--soft` | #55504A | 85, 80, 74 | Service descriptions, process text and answers |
| Alabaster | `--alabaster` | #FAF8F4 | 250, 248, 244 | Page, cards and light lettering on dark surfaces |
| Stone | `--stone` | #EFECE6 | 239, 236, 230 | Alternating bands and cards |
| Pale brass | `--mat` | #F1E8D4 | 241, 232, 212 | Image mats, audience panels and footer |
| Hairline | `--line` | #D8D2C6 | 216, 210, 198 | Decorative dividers |
| Brushed brass | `--brass` | #C9A773 | 201, 167, 115 | Pipe runs, frame outlines, ornaments on obsidian and the primary button border |
| Deep brass | `--deep` | #7E5E35 | 126, 94, 53 | Captions, link arrows and small accents on light surfaces |

All nine colours have red ≥ green ≥ blue. The two translucent colours use the same obsidian channels. `--shade` is `rgb(24 23 21 / .92)` and `--fade` is `rgb(24 23 21 / .81)`. The navigation and copy gradients end at `--clear` (`transparent`). The dialog backdrop uses `--fade`. `currentColor` inherits the element’s foreground.

### Contrast on light surfaces

The WCAG ratios below come from the sRGB values in `site.css`. `python3 qa/contrast.py` checks each text pair against 4.5:1 before rounding. It writes the results to `contrast.md`.

| Foreground | Alabaster | Stone | Pale brass |
|---|---:|---:|---:|
| Charcoal | 15.14:1 | 13.62:1 | 13.18:1 |
| Soft ink | 7.52:1 | 6.77:1 | 6.55:1 |
| Obsidian | 16.89:1 | 15.19:1 | 14.70:1 |
| Deep brass | 5.59:1 | 5.03:1 | 4.87:1 |
| Brushed brass, decoration only | 2.14:1 | 1.92:1 | 1.86:1 |
| Hairline, decoration only | 1.42:1 | 1.28:1 | 1.24:1 |

The lowest specified text contrast is **4.87:1** for deep brass on pale brass. Reserve brushed brass on light grounds for decorative runs and outlines. Use deep brass for text, arrows, collars, ticks and bubbles on these grounds.

### Contrast on dark surfaces

| Foreground | Obsidian | Charcoal |
|---|---:|---:|
| Alabaster | 16.89:1 | 15.14:1 |
| Brushed brass | 7.90:1 | 7.08:1 |

The primary WhatsApp button uses an inset brass outline to separate it from the obsidian closing band. The outline leaves the button dimensions unchanged.

### Photographs and overlays

The navigation fade spans 80px and reaches 81% opacity at 56px. The lower scrim follows the copy block, reaching 81% at 55px and 92% at the bottom. The image between the fades remains unfiltered. At 81% opacity over pure white, the calculated contrast for alabaster is at least 9.20:1 when each blended background channel is rounded up. The browser check in `qa/hero-contrast.mjs` measures the actual photograph behind each label.

## Typography

- Familjen Grotesk at weight 600 sets the wordmark, headings, menu links and step numbers. The file is `fonts/display.woff2`.
- Cabin at weight 400 sets body text and controls. The file is `fonts/body.woff2`. Body text is 18px and the minimum text size is 16px.

Both fonts load from this site. The page preloads both files, and local fallback faces use adjusted metrics to keep line breaks stable. All copy is in English.

## Brass run and spirit level

- **Section edges** use a 120 × 18px spirit level centred on a thin divider. Two ticks frame a 10px bubble. These decorative details stay hidden from screen readers.
- **Image frames** have a pale brass mat and one rounded corner at the lower left. A 4px brass pipe turns at the top left and ends in a small collar.
- **Heroes** fill 100svh on Home and 76svh on inner pages, with a 520px minimum. The heading and short line sit directly on the lower left of each photo. Home also has the “Our story” link. The header turns solid after the hero. Run `node qa/hero-brightness.mjs` to compare the centre of the rendered photo with its local WebP.
- **Menu** links branch from a vertical brass pipe in an obsidian panel that opens from the right. The panel takes 88% of the screen width up to 420px. Keyboard focus stays inside until the menu closes, then returns to the menu button. Reduced motion replaces the slide with a fade.
- **Services** appear as three linked cards on Home and Services. A single brass pipe connects the cards across the top on desktop and down the left on phones. Each card contains a portrait image, heading, description and arrow.
- **Process steps** follow a vertical brass line. Each 48px valve handwheel contains a step number and turns a quarter rotation as it comes into view. Reduced motion keeps it still. A 4:5 image alternates sides with the text on desktop and comes first on phones.
- **Contact** sits on an obsidian band. It includes the WhatsApp button, phone link, Al Rashidiya 1 address, map and reviews link. The floating WhatsApp action appears after the hero.
- **Footer** uses a pale brass background with the name, navigation, city and phone number.

## Name, location and contact

Use **Top Line Plumbing Services** in full and retain “Top Line” in the existing short links. The business is in Al Rashidiya 1, Ajman. The extra location term in the map query belongs to the listing name. Preserve the map link and place ID.

Visitors can describe a leak, drip or blockage, share a photo and arrange a visit by message. The phone number is **050 271 9952**. The owner still needs to confirm WhatsApp on this number. The Google rating was not read live, so the closing section links to “Read our reviews on Google” without a score or review count.

## Services

The listing identifies the business as a plumber. The three pages group common plumbing problems by the part of the home that needs attention.

| Page | File | Hero image |
|---|---|---|
| Leaks & pipe repairs | `services/leaks-pipes.html` | `svc-leaks` |
| Taps, showers & toilets | `services/taps-showers-toilets.html` | `svc-fixtures` |
| Drains & blockages | `services/drains-blockages.html` | `svc-drains` |

[The page and image map](SECTIONS.md) lists each section and its design sources. The images serve as style inspiration and do not document client projects.

## Awwwards design sources

The original design notes draw on these Awwwards descriptions.

| Reference | Design idea |
|---|---|
| [Wallis Plumbing London](https://www.awwwards.com/sites/wallis-plumbing-london) | Plain service explanations and a local focus |
| [GM Plumbing Corporation](https://www.awwwards.com/sites/gm-plumbing-corporation) | Architectural structure for the pipe lines and service cards |
| [Water by Falmec](https://www.awwwards.com/sites/water-by-falmec) | Bright, close views of taps and fittings with generous space around them |

## 21st.dev design sources

The components informed the design. No component code was fetched.

| Section | Awwwards reference | 21st.dev component | URL | Status |
|---|---|---|---|---|
| Header + riser-panel menu | GM Plumbing Corporation | @wensity navigation-menu (Navigation Menu, redrawn as a right-hand panel with a vertical riser and branch stubs) | https://21st.dev/@wensity/components/navigation-menu | design followed, coded fresh |
| Home hero (full-bleed photo, no box) | Water by Falmec | @felipemenezes098 hero-07 (Hero 07, with text directly on the photograph) | https://21st.dev/@felipemenezes098/components/hero-07 | design followed, coded fresh |
| Section edges (spirit level) | GM Plumbing Corporation | @preetsuthar17 separator (Separator, as a hairline with a level vial and bubble, no text) | https://21st.dev/@preetsuthar17/components/separator | design followed, coded fresh |
| Brand story / About | Wallis Plumbing London | @shadcnspace about-us-section-01 (About Us Section 01, for the business story) | https://21st.dev/@shadcnspace/components/about-us-section-01 | design followed, coded fresh |
| Manifold services (home + index) | GM Plumbing Corporation | @kavikatiyar cards-grid (Cards Grid, as three cards fed by one pipe) | https://21st.dev/@kavikatiyar/components/cards-grid | design followed, coded fresh |
| How we work / service steps (pressure line) | Wallis Plumbing London | @olewandowski1 how-it-works-2 (How It Works 2, as a static vertical pipe with handwheel numerals) | https://21st.dev/@olewandowski1/components/how-it-works-2 | design followed, coded fresh |
| What's included | Water by Falmec | @uiable block-feature-32 (Block Feature 32, no icons) | https://21st.dev/@uiable/components/block-feature-32 | design followed, coded fresh |
| Fittings row | Water by Falmec | @ddoemonn snap-carousel (Snap Carousel, adapted as a static group of fitting details) | https://21st.dev/@ddoemonn/components/snap-carousel | design followed, coded fresh |
| Before we visit / who it's for | Wallis Plumbing London | @shadcnspace checkbox-05 (Checkbox 05, as a static list, no checkboxes) | https://21st.dev/@shadcnspace/components/checkbox-05 | design followed, coded fresh |
| Plumbing notes gallery | Water by Falmec | @moumensoliman gallery-grid-block-shadcnui (Gallery Grid Block, static) | https://21st.dev/@moumensoliman/components/gallery-grid-block-shadcnui | design followed, coded fresh |
| FAQ & booking | Wallis Plumbing London | @alwkala accordion (Accordion, calm version) | https://21st.dev/@alwkala/components/accordion | design followed, coded fresh |
| Closing + contact | GM Plumbing Corporation | @shadcnstore cta-section-3 (CTA Section 3) | https://21st.dev/@shadcnstore/components/cta-section-3 | design followed, coded fresh |
| Footer | Wallis Plumbing London | @ln-dev7 footer-16 (Footer 16) | https://21st.dev/@ln-dev7/components/footer-16 | design followed, coded fresh |
| Floating WhatsApp | Water by Falmec | @motiondotdev motion-floating-action-button (Motion Floating Action Button, single action, a plain link) | https://21st.dev/@motiondotdev/components/motion-floating-action-button | design followed, coded fresh |
