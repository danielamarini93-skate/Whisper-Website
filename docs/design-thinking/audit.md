# Preliminary audit: Whisper X product page (dev) and the old store

_4 Dec 2026 · Dev page: https://www.cooldesign.cloud/whisper-dev/prodotto/whisper-x/ · Old store: https://whisper-system.net/whisper-store/?product_cat=bidirectional_

**How to read this.** Each point is labelled:
- **Observed:** seen on the page.
- **Data:** measured with a tool (axe-core 4.10, page source, Playwright at 1440 px and 390 px).
- **Recommendation:** what to do about it.

Screenshots are in [`audit/`](audit/). The dev server returned a 502 error once out of about six loads; it's a dev site, so that isn't counted below.

## Ranked: the 12 problems that matter most

| # | Problem | Type | Impact | Who fixes it |
|---|---|---|---|---|
| 1 | **Wrong price.** The page and its product data say **€459.00**; the price list says **€90** incl. VAT. | Observed + data (schema.org `price: 459.00`) | Blocks sales: a buyer either leaves or buys at 5× the price | Site owner (product data) |
| 2 | **Specs contradict the brief.** The page says "USB-C, 60 minutes", "100m+", "Replaceable battery" and "Battery type: Rechargeable". The brief says **magnetic base**, 1 h charge, **100 m**, **35 h battery life** and 26 g, and doesn't mention a replaceable battery. | Observed | Trust, plus returns if the product differs from what was promised | Whisper to confirm; site owner to correct |
| 3 | **Nothing says a receiver needs a transmitter.** A first-time buyer can order 30 Whisper X and nothing to talk through. The old store had a box: "You are buying only a receiver. If you also need a transmitter, choose the Kit". | Observed (old vs new) | Wrong orders, returns, support calls | Design |
| 4 | **Built for one unit only.** A quantity stepper and "Buy now" is all there is: no total for 30, no charging base or bag, no kit. The price list defines 3 kits (X standard, X UV, Y); the old store sold kits as a dropdown ("1 Transmitter + N Receivers"). | Observed | Lost system sales, the main revenue | Design + site owner |
| 5 | **The trust and payment layer is missing.** The old store showed secure payment, money-back, "Shipping: 24h from payment", customer care, a 24-month warranty, PayPal pay-in-3 and payment logos. The dev page has an empty "Delivery worldwide" accordion. | Observed (old vs new) | Conversion | Design + Whisper (confirm the wording) |
| 6 | **One product image; the video shows as a black block.** The old store had a 31-image gallery and a video. The dev video file loads (`whisper-X.mp4`, HTTP 206) but shows black, with no poster frame. | Observed + data | People can't see scale, fit or the in-ear use | Site owner (poster image, more photos) |
| 7 | **Empty sections:** "Accessories" (accordion), "Transmitter and accessories" (a heading with nothing under it) and "Reviews 0". | Observed | Looks unfinished; dead ends | Design + site owner |
| 8 | **Zoom is blocked on phones** (`maximum-scale=1`). | Data (axe: `meta-viewport`, critical) | WCAG 1.4.4 failure, the same as the main site | Site owner (the child theme already fixes it) |
| 9 | **Low contrast:** description and feature text is #999 on #333, **4.43:1**, below 4.5:1, on 9 elements. A footer link is at 2.84:1. | Data (axe: `color-contrast`, `link-in-text-block`) | Readability, WCAG 1.4.3 | Design (use the UI Kit tokens) |
| 10 | **Two font families mixed:** Montserrat on the title, price and buttons, Geist on the body, plus Arial in places. The UI Kit uses Geist only. | Data (computed styles) | Brand consistency | Site owner (theme options) |
| 11 | **"Buy now" squeezed on mobile:** a 76 × 70 px button with the label wrapped onto two lines, next to the stepper and a wishlist heart. | Observed + data | The main action looks broken on the device most people use | Design |
| 12 | **Broken ARIA and unnamed controls:** the accordion uses `aria-expanded` on an element where it isn't allowed; the burger menu link has no accessible name. | Data (axe: `aria-allowed-attr` critical, `link-name` serious) | Screen-reader users can't open the menu or tell the state | Site owner |

## Also noted

- **Observed:**
  - The **Black Friday** promo bar is live on both sites.
  - There's **no breadcrumb**. The old store had "Shop / Bidirectional / WS2 Receiver".
  - There's **no SKU**. The old store showed it; buyers reorder by code, such as RX/XS.
  - The URL uses the Italian `/prodotto/` path with English content.
  - The nav has "Sport Shop", which isn't in the agreed navigation.
  - Ratings aren't shown, which is right while there are no reviews.
- **Data:**
  - The schema.org Product has `sku: 158`, which is the WordPress post ID, not RX/XS, and price 459.00.
  - There's no meta description.
  - The page is set to `noindex, nofollow`, which is right for a dev site; remove it at launch.
- **Observed:**
  - "Description" and "Reviews 0" are tabs below a dark hero, then a long white gap before "Ready to try Whisper X?". The page's rhythm breaks.
  - The CTA "GET YOUR WHISPER" in the final banner opens the general quote route, which competes with "Buy now".

## What the old store does that we must keep

Checked on the WS2 receiver, WS2 promo kit, charging case and both category pages. The column on the right shows whether the dev page has it.

| Feature on the old store | Dev page | Keep? |
|---|---|---|
| Breadcrumb (Shop / Category / Product) | No | **Keep** |
| Sale price: crossed-out original, current price, "VAT INC.", PROMO badge | Price only | **Keep** (Woo regular and sale price); the label becomes "incl. VAT" |
| "From €…" price on kit products | No | **Keep** for kits |
| Kit picker: "KIT 1: 1 Transmitter + 1 Receiver … KIT 10" (Woo variations) | No | **Keep and improve:** becomes "Build your system" |
| "You're buying only a receiver — choose a kit" box | No | **Keep** (rewritten) |
| What's in the box | No | **Keep** (content TBC for X) |
| Warranty (24 months) next to the price | No | **Keep** (the brief says 2 years) |
| PayPal Pay Later: 3 interest-free payments above €30 | No | **Keep** if still offered (TBC) |
| Payment logos: PayPal, Visa, Mastercard, Amex, Stripe, Apple Pay, Google Pay | No | **Keep** |
| Trust list: secure payment, money-back, shipping 24 h from payment, customer care | Empty accordion | **Keep**, wording to confirm |
| SKU and categories | No | **Keep** SKU; categories become the breadcrumb |
| Gallery with arrows and thumbnails, video in the description | 1 image, black video | **Keep** |
| Technical info, user manual, FAQ (separate sections) | Spec table only | **Keep**: downloads and FAQ |
| Related products with prices | Empty | **Keep**: compatible accessories |
| EN / IT / ES language switch | EN only (for now) | Later |
| "Right of withdrawal" page link | Not in the dev footer | **Keep** (legal, EU) |
| Floating mini basket | Side cart | Keep the side cart |

## What the dev page does better (keep it)
- A clean, modern look, closer to the UI Kit than the old store.
- A key-features list near the price.
- A spec table with zebra rows.
- An in-page "Ready to try Whisper X? Get personalised assistance" route for people who'd rather talk.
- A side cart in place of a page reload.
