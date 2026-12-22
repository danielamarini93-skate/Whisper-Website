# Design build summary: shop product page + system builder

_Stage 2 of 3 · 5 Dec 2026 · Status: **built, waiting for Dani's review**_

**Claude Design canvas:** https://claude.ai/artifact/YPGJk3ZEvCXHS334QPjB8g (private until shared from its Share menu)

Built on the [Whisper UI Kit](https://claude.ai/artifact/9Qg4axyQyZoYDvsheAM6wE), installed on the canvas, so the Theme menu shows the kit's colours and type. Light theme only; phone 390 px and desktop 1440 px. Screens for the client.

## What's on the canvas

| Row | Frames | States |
|---|---|---|
| **1 · Product page: Whisper X** | Desktop; phone | Default; specs accordion open (phone); on sale; out of stock; added to basket (desktop and phone, side basket open) |
| **2 · System builder (step 2)** | Desktop ×2, phone ×2, side basket | Started from Whisper X (1 receiver); 30 guests on the Whisper X standard kit; over 60 guests (quote prompt, phone); all added to basket |
| **3 · Template check** | Infinity transmitter (desktop); charging base for Whisper X (phone) | Same layout, fed by different product data |
| **4 · Header and footer** | Header closed, Technology open, Whisper Active open, "Get your Whisper" open; phone menu; footer | Copied from whisper-system.net |
| **5 · Every section expanded** | Desktop; phone | All accordions open, for any of the 15 products (Tweaks → product) |

The frames marked as interactive work in Play: quantity steppers, the gallery thumbnails, "Add to basket" (opens the side basket), "Add" in "Complete your system", the kit presets and guest/guide steppers in the builder, and "Add all to basket".

## Design decisions (from Dani's feedback of 5 Dec)

- **The product page is a shop page, and minimal.** Above the fold: gallery, name, one line, price incl. VAT, SKU, stock, four key facts, a "receives only" note, quantity and "Add to basket". Then one quiet link, "Need a whole system? Build it", and a single trust line (warranty, lifetime support, returns).
- **Technical detail is in accordions** (the kit's Accordion), keeping every section of the old store: Description, Technical info for this product, Technical info for what it needs (the transmitter on a receiver page, the receivers on the transmitter page), What's in the box, User manual, Delivery, returns and warranty, and FAQ. Closed by default on desktop, as the kit says for product pages. Inside the panels, content is laid out as real tables, not lines of text: specs grouped into Radio, Audio, Battery and charging, Size and weight, Warranty and support; an X / Y / transmitter compare table with the current product highlighted; What's in the box and Delivery as two-column tables; the user manual as download rows (PDF, size, Download).
- **All 15 products have their full specs**, from the e-commerce brief (sections 6–9). The English content is in [`product-content.md`](product-content.md), and the canvas reads the same data.
- **"Goes well with"**: four compatible products in one row (two on phone), each with a small "Add".
- **The system builder is its own step**, between the product page and the basket, with a 3-step indicator (Product → Your system → Basket and checkout):
  - **"Start from a kit":** guests and guides steppers, and three kit presets (Whisper X standard, Whisper X with UV-C, Whisper Y). A preset fills the table, following the price list's kits: one base or case per 30 receivers, one bag per 60, and a clip mic, USB-C cable and dual adapter per transmitter.
  - **"Mix and match":** all 15 products, grouped by shop category, each with unit price, quantity stepper and line total. Any line can be changed.
  - **"Your system":** counts, live checks ("Add a transmitter: receivers need one to hear the guide"; "Charging for all 30 Whisper X"), total incl. VAT, price per guest, "Add all to basket", "Get a quote", "Rent instead".
  - **Over 60 receivers:** an info alert offers a quote.
  - **Check value:** 30 guests on Whisper X standard = €3,241.00 (€108.03 per guest), as in the concept.
- **Side basket**: slides in after "Add to basket". For a single receiver it shows "Complete your system" (transmitter and charging base, one tap each, plus "Build the whole system"). After the builder it lists the whole system with the price per guest.
- **Header and footer**: exact copies of the live site (7 Dec 2026), in plain markup with the live logo, icons, flags, menu photos and fonts (Montserrat in the top bar, Geist elsewhere). Not built with the kit's Header and Footer any more.

## Template: what changes per product

The product page is one layout fed by product data (WooCommerce fields and attributes):

| Block | Receiver | Transmitter | Accessory |
|---|---|---|---|
| Eyebrow | "Infinity™ receiver" | "Infinity™ transmitter" | Shop category |
| Key facts (4) | Battery, weight, range, charge time | Band, range, receivers, charging | Capacity, charge time, contacts, fits |
| Note | Receives only; needs a transmitter | Talks to X and Y; add receivers | "Fits Whisper X only" |
| "Build it" link | Shown | Shown | Hidden |
| Accordions | 7 | 7 | 5 (bases, case) or 3 (bag, mics, cables, lanyards) |
| Related row | "Goes well with" | "Microphones and power" | "Works with" |

## Kit components used

Header, Button (primary, secondary, ghost), IconButton, Icon, Badge, Accordion and Alert, mounted from the kit's bundle.

**New patterns, proposed as kit additions** (built as canvas markup for now): ProductBuyBox (gallery + buy box), quantity stepper, shop product card, SystemBuilderTable (kit presets, rows, summary) and SideBasket.

## Kit update to propose

- **Accordion with rich content:** the kit's Accordion only takes plain-text answers. The shop panels need tables and download rows, so they are built from the kit's accordion classes (`wh-acc`, `wh-acc__item`, `wh-acc__btn`, `wh-acc__panel`). Proposal: let the kit Accordion take any content in a panel.

## Assumptions and TBC

- **Copy:** translated from the e-commerce brief and price list. TBC items are marked on the screens: delivery times and costs, returns wording, box contents, the manual PDF files (the download rows link to placeholders), and how many receivers one transmitter serves.
- **Photos:** only cut-outs of Whisper X, Y and the transmitter exist; other tiles say "Photo TBC".
- **Sale state:** the price (10% off) is an example only.
- **Out of stock:** the "back in [date]" line and "ask us when it is back" are proposals.
- **Nav and footer (Dani, 7 Dec 2026):** exactly as on the live site, with these changes:
  - "Sport Shop" is now **Whisper Active**: the desktop menu item and its dropdown, and the phone menu button (was "Shop sport");
  - "Get your Whisper" opens the 3-card dropdown, and **Buy online** goes to the shop home;
  - the XMAS SALE pill is kept, as live, and links to the shop home;
  - the Whisper Active links (WS2, Mini) point to the shop home until the Whisper Active area is designed;
  - the basket icon goes to the basket;
  - below 1100px wide the header switches to the phone layout (logo and menu button), so the nav never collides with the button. TBC: the live site's own breakpoint.
  - for accessibility, the live light-teal hover and the teal-filled open button are not copied (both below 4.5:1). See the CTA and link rule below.
- **One rule for every CTA and link (Dani, 7 Dec 2026: "CTA and links need to follow the same logic all the time"):**
  - buttons: pill, 13px uppercase label, trailing arrow, and the arrow is always the colour of the label;
  - primary: a gradient from black to a very dark teal (#000 → #0C3134 → #1A4F53), white label; hover and open: the teal side slides across (Dani, 7 Dec 2026);
  - secondary on light grounds: dark outline, dark label; hover stays an outline, with a pale teal-grey tint (#EEF4F4) and a firmer border, never a jump to a fill (Dani, 7 Dec 2026);
  - outline on dark: white outline, white label; hover stays an outline, with a faint white tint and a full-white border;
  - teal fill: the hero CTA only;
  - text links inside page content: teal #0A6E71 (6:1 on white), underlined; hover dark;
  - nav and menu links: black or grey text; hover and open add an underline, never a colour change alone;
  - focus: the teal ring everywhere.
  - **Bug fixed:** the shop stylesheet coloured every link in a page teal, and that beat the kit's button colours, so buttons that are links ("Shop all products", "Go to checkout") had teal labels on dark. The teal now applies only to plain text links inside the page content.
- **Live prototype:** a separate Claude Design canvas, https://claude.ai/artifact/2GnzxQx76LoXczP1k5wPfb. It opens on the shop home, full window, and every link moves between the real pages: shop home, category, all 15 product pages, the builder, basket, checkout and order confirmed. Pages are fluid, so the same link works on a phone. It is a copy: changes made on the design canvas must be copied to it.
- **Full-page prototype (18 Dec 2026):** https://claude.ai/artifact/NqwGck36CJ36kixEQWkgwR. The same pages as a plain web page, with no canvas around them, opening on the shop home. Use this link to share. It is a copy: rebuild it whenever the live prototype changes.
- **Tokens:** the kit publishes `tokens.json` but no `tokens.css`, so the canvas carries a `tokens.css` written from `tokens.json` (light values).
- **Side basket after the builder** shows the 30-guest system; in a real build it lists whatever the table holds.

## Next steps (ranked)

1. **Dani reviews the canvas:** what to keep, change or drop. Then share it with the client from the canvas's Share menu.
2. **Whisper:** answer the TBC list above, and supply photos of the base, case, bag, microphones and lanyards.
3. **Site owner:** confirm that one click can add a whole system to the WooCommerce basket (a plugin or a child theme function), and that a side basket is possible on BeTheme.
4. **Dani:** decide whether the new patterns (buy box, stepper, product card, builder table, side basket) join the UI Kit.
5. **`/design-review`:** accessibility and copy pass on the approved screens, then the hand-off notes for the site owner.

## Update: the whole Infinity shop (4 Dec 2026)

Built from the Whisper Infinity price list (PDF, IT) and checked against the live Technology page.

- **Screens added:**
  - shop home, desktop and phone (row 6);
  - category with filter chips, desktop and phone, plus one filtered by "charging" (row 6);
  - a desktop product page for all 15 products, plus phone pages for the transmitter and the clip mic (row 7);
  - basket, checkout and order confirmed, desktop and phone (row 8).
- **Images:** product cut-outs and dimension drawings taken from the PDF. They're low resolution, so Whisper needs to supply high-resolution files.
- **Kits:** the PDF's 3 kits (page 12) are presets in the builder. For 30 guests and 1 guide, incl. VAT:
  - Whisper X standard: €3,241.00;
  - Whisper X with UV-C: €3,381.00;
  - Whisper Y: €3,241.00.
- **Coming soon:** Travel Kit bag Small (48 X / 44 Y) and Large (60 X / 66 Y). No price, with a "Notify me" button.
- **Product page, changed after Dani's feedback:** no accordions.
  - The buy box is on the right.
  - Below it, real tabs: Overview, Technical info, Essentials, Downloads, FAQ.
  - **Technical info:** the dimension drawing next to 4 key figures in teal on dark tiles, then one spec table in card style. Each group is a row: a teal icon and the group name on the left, then the specs four across, with each label right above its value. On phone it's the same card, with the group name above its specs and the specs two across.
  - **Essentials** (one-word tab name; other options: Compatibility, System):
    - top row: two equal cards, In the box (picture and items) and Delivery and care (delivery, 2-year warranty, lifetime support);
    - below: "Works with" as a row of 4 product cards, each with a picture, a tag ("Needed: one per guide" in teal), the name, the price and Add.
    - The compare table is gone.
  - Only the chosen tab shows, so related products come up sooner.
- **Product cards line up:** names take two lines, and the price and Add button are pinned to the bottom of each card.
- **Matched to the live site (whisper-system.net):**
  - spec tables follow `.specs-compare`: uppercase column heads, zebra rows with rounded ends, no borders;
  - the FAQ uses the `mfn-toggle` +/− pattern, in two columns, with "Good to know. Frequently asked." as the heading;
  - category cards follow the "Charging and carrying" cards.
- **New fact from the live site:** one transmitter serves 100+ receivers.
- **Conflicts, TBC with Whisper:**
  - Whisper Y battery: 150 h in the price list, "up to 160 h" on the live site.
  - Names: the live site uses X-Charge, X-Charge UV, Y-Charge, Transmitter Charge and Round Bag; the price list uses none of them.
- **Checkout, TBC:** countries, courier options and costs, payment methods, Italian invoice fields (SDI / PEC), terms of sale. The names in the checkout are examples.
- **Kit update to propose:** the "Accordion with rich content" proposal is withdrawn. The shop now needs two components instead: Tabs and a FAQ toggle list.
- **Look:** a dark "techy" version (graphite image stages, grey page, dark bands) was tried and reverted at Dani's request. The shop stays on the light UI Kit look.
- **All products:** every product page uses the same component, so all 15 get the tabs, the spec table and Essentials.
- **Get your Whisper dropdown, redesigned (Dani, 7 Dec 2026):**
  - a short heading ("How would you like your Whisper?") over three photo cards: Rent (tour group photo), Buy online (Whisper X, Y and transmitter photo), Custom order (transmitter close-up);
  - each card: the photo, a teal-gradient icon on a grey circle, the title, the live sub-line, and one action in the button label style (Request a quote, Shop now, Find out more);
  - hover: the card lifts, its border goes dark, the photo zooms slightly and the arrow moves;
  - in the shop, Buy online is the current card: a teal border, a "You're in the shop" badge, `aria-current="page"`, and its action reads "Shop home";
  - on the canvas: "Get your Whisper open" (in the shop) and "Rent hovered" artboards in row 4; the header has two Tweaks, `current` (shop / none) and `hoverCard`.
- **Product page layout (Dani, 7 Dec 2026):** on desktop the images scroll on the left and the buy box on the right stays in view (sticky). The images sit in a grid: one large, then pairs, and a last single image goes wide (16:10). On phone nothing changes: one large image with thumbnails, then the buy box. The desktop product boards are 3,400 to 3,500px tall now; the row below moved down 200px.
- **Better photos (Dani, 7 Dec 2026):** detail crops from the live site's high-resolution photos, with no text in the crop:
  - Whisper X: the X worn on the ear (close-up), and a cruise tour group wearing X;
  - Whisper Y: Y worn around the neck with an earphone, and a museum group wearing Y;
  - Infinity transmitter: the transmitter with Y and X (studio shot);
  - Get your Whisper cards: Rent, the cruise group; Buy online, Y and the transmitter glowing; Custom order, the museum group.
  - The "Photo TBC" placeholders on the X and Y pages are gone. Source photos: `ragazzo-con-WhisperX`, `ADV_COMPOSIT_web`, `XYK_V2-web`, `crociere`, `enhanced_museum` (whisper-system.net uploads).
- **Product card hover (Dani, 7 Dec 2026):** category cards and Related products cards share one hover, as the kit's card rule: the image area lifts 2px with a shadow, the product zooms 4%, the name underlines; keyboard focus shows the teal ring and the same lift; no motion with reduced-motion on. Related products cards now link to their product page. "You may also need" is renamed **Related products**.
- **Buttons, in the UI Kit too (7 Dec 2026):** the kit now has the black → #0C3134 → #1A4F53 primary gradient (new token `grad-btn-mid`) and outline hovers that stay outlines (`tint-hover` #EEF4F4 and `tint-active` #E1EBEB on light, 10% white on dark). The child theme's `whisper-kit.css` is regenerated, `betheme-adapter.css` matches, and `WHISPER_KIT_VERSION` is 1.0.1.
- **No separate system builder in the sale flow (Dani, 7 Dec 2026):**
  - buying works like any shop: every Add (buy box, Related products, Works with, product cards, kits) adds the product and opens the side basket, as the live site does;
  - a **System check** sits in the side basket (compact) and on the basket page (full). It shows once the basket has receivers or a transmitter, and says what the system still needs, each with Add, plus "Add everything missing" and a short "Often added" list. When nothing is missing it shows "Complete" and a one-line summary. Rules: a transmitter when there are receivers; receivers when there is a transmitter; one charging base (or the UV-C case for X) per 30 Whisper X, one base per 30 Whisper Y. Often added: a bag per 60 receivers, a clip microphone and a USB-C cable per transmitter. Whisper Active products are not checked;
  - the builder is **parked** on the canvas (row 2, "Parked" in each title, with a note) for the future rent journey. Nothing in the shop links to it, and it's out of the prototype.
- **Side basket, following the live site's Side Cart (7 Dec 2026):** bag icon with the count, "Your basket", close; a green "added" line; each line with picture, name, unit price incl. VAT, −/+ quantity, bin and line total; the System check; then subtotal, a VAT and delivery line, Checkout · total, View basket and Continue shopping. On a short window it fits the window height and follows the scroll.
- **Shop home without a hero (Dani, 7 Dec 2026):** a short title ("Radio guides, bought online.", on a dark band in the kit's dark surface, with the teal gradient on "bought online." and an outline All products button), the four reassurance points, the 3 Infinity kits (**Add kit to basket** puts all 7 lines in the basket at once), **Most bought** (8 products from both ranges, list TBC with Sara) with **View all products**, the Infinity family tiles, and **Other ways to get your Whisper.** as three photo link cards (Get a quote: large group; Rent Whisper: cruise group; Talk to us: Whisper X on the ear), each with a title, one line and one action, no underlined text, and the card hover.
- **All products, both ranges (Dani, 7 Dec 2026):** filter chips All / Infinity / Whisper Active (37 products). The 20 Whisper Active products come from the live shop (list in `whisper-active-products.md`), with list prices; promo prices TBC with Sara. Until they get their own pages, Whisper Active cards link to the live shop. The WS2 and Mini Sport Promo Kits show "From €285.00" / "From €250.00" and **Choose size**, since each comes with 1 to 10 receivers. White-background Active photos blend into the grey card. The builder promo is gone. The "filtered" artboard now shows Whisper Active.
- **Side basket stepper, compact (Dani, 7 Dec 2026):** a 32px −/+ pill with 14px numbers, the line total on the same line; each button keeps a 44px tap area.
- **Quantity badges on checkout thumbnails** now show as a small black count dot, not a dashed box.
- **Checkout header, as the live store (Dani, 7 Dec 2026):** the live WooCommerce cart and checkout keep the normal site header (logo, menu, account and basket icons) and footer, with numbered steps under it. The checkout now does the same: the shared site header and footer, a breadcrumb Shop / Basket / Checkout, then the steps. The separate "Secure checkout / Back to basket" bar is gone. On phone, the order summary bar is a full-width strip. Quantity badges on the order thumbnails no longer show a dashed box around the number.
- **Kits above the fold (Dani, 7 Dec 2026):** the title band is shorter (44px heading, no button: Dani removed "All products" from it), the kits head is one line with the copy beside it, and each kit card shows its price, per-guest price and **Add kit to basket** before the parts list ("In the kit"). The four reassurance points moved below the kits. At 1440 × 900 and 1280 × 800 the three kits, with price and button, are in the first screen; on phone (390 × 844) the first kit is, with the long lines hidden.

## Update: "Works with" filter (18 Dec 2026)

The category page has a second row of chips, **Works with**: Any, Whisper X, Whisper Y, Infinity transmitter. Choosing a device shows the Infinity products that work with it, using the compatibility in the e-commerce brief (3.3); the dual USB adapter counts as universal. The row is hidden when Whisper Active is chosen. Updated in the live prototype and the full-page copy.


## Update: one-way / two-way and technical filters (22 Dec 2026)

Following Dani's answers of 22 Dec (see `shop-scope.md`). Updated in the live prototype (version 23) and the full-page copy.

- **Shop home:** "Most bought" is replaced by **"One-way or two-way?"**, two cards:
  - **One-way:** "One voice, the whole group listens." Infinity and Mini Sport; 2.4 GHz, up to 100–150 m.
  - **Two-way:** "Talk, and hear them answer." WS2; UHF 769–928 MHz, up to 500 m.
  - Each card opens All products already filtered (`Category.dc.html?comm=one` or `?comm=two`).
- **All products:** below "Works with", three rows of **technical filters**: Communication (one-way, two-way), Range (up to 100, 150 or 500 m), Frequency (2.4 GHz, UHF 769–928 MHz). Each chip shows how many products match; chips that would give no results are greyed out. A "Clear filters" link appears when a filter is on.
  - Every product takes the specs of its system: Infinity one-way, 2.4 GHz, 100 m (price list); Mini Sport one-way, 2.4 GHz, 150 m; WS2 two-way, UHF, 500 m (live shop). The three shared Whisper Active accessories (10-port charger, mini USB cable, belt clip) count for both Active systems.
  - Filters by use case are for step 2.
- **Whisper Y:** battery is now 160 h everywhere (card, product page, home tile).

## Update: simpler side basket and home (22 Dec 2026, after the review with Alessio)

- **Side basket:** one main button (Checkout · total). "View basket" is a text link; "Continue shopping" is gone (close with the X or the backdrop). System check: when one thing is missing it has its own Add; when more are missing there is a single "Add everything missing". "Often added" shows at most 2 items, each with a "+ Add" text link.
- **Shop home:** the "One transmitter. Every receiver." tiles are removed (they repeated the kits and the one-way card). The home is now: kits, guarantees, one-way / two-way, other ways to get Whisper.
- **All products:** technical filters are Communication and Range. Frequency is removed to keep filters simple; size (weight) not added.
- Draft email to Sara with the open points: [`email-sara-2026-12-22.md`](email-sara-2026-12-22.md).
