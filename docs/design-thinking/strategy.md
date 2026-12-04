# Whisper shop product page — UX strategy

_Version: 0.1 · Date: 2026-12-04 · Based on: brief v0.1_

## The problem
Buyers can't tell what they need or what it costs: the dev page sells one receiver, at the wrong price, and never says a group also needs a transmitter, charging and a bag.

## Positioning
- **For:** guides, tour operators, venues and schools.
- **Who need:** clear group audio they can rely on all season.
- **We offer:** the Infinity system: X and Y receivers that work together with one transmitter, 35 to 150 hours of battery life, priced incl. VAT, with lifetime technical support.
- **Unlike:** Sennheiser (dealer or quote only, family discontinued), and budget kits sold on marketplaces in fixed sizes.
- **Proof:**
  - invented the radio guide in 1999;
  - 2-year warranty;
  - CE, FCC and RoHS;
  - support for the product's whole working life.

## Strategic priorities
1. **Get the facts right:** the price (€90 incl. VAT), specs from the brief, SKU. Serves trust and conversion. A wrong price or spec ends the sale and causes returns.
2. **Sell the system, not the part.** Add "Build your system": guests → receivers, transmitter, charging, bag, with a live total. Serves average order value and fewer wrong orders. It's the gap no competitor fills.
3. **Make buying one effortless.** A receiver-only path, compatibility in plain words, a sticky "Add to basket" on mobile. Serves single buyers and replacements.
4. **Bring back the old store's trust layer:** delivery, returns, warranty, payments, pay-in-3. Serves conversion. Customers already had it; losing it is a step back.
5. **One template, driven by WooCommerce data.** Every block maps to a Woo field or an attribute in the brief, so all 15 products work without one-offs. Serves build cost and consistency.

## What we won't do (for now)
- Invent volume discounts: there are none confirmed, so totals are the sum of the parts.
- Show reviews or ratings: there are none yet.
- Italian or Spanish copy: English first.
- A subscription or rental checkout on the product page: we link to the Rent page instead.

## Experience principles
1. **Facts before adjectives.** Battery hours, grams, metres and euros carry the page, not "next-generation".
2. **Never let a buyer leave without what they need.** Every product says what it works with and what else is needed.
3. **One clear action per view.** "Add to basket" is the one main button; "Get a quote" and "Rent" are secondary.
4. **Phone first.** The buy box, the system builder and the total all work at 390 px, with the total and main button sticky.

## Riskiest assumptions & how we'll test them
| Assumption | Risk if wrong | Test |
|------------|---------------|------|
| Fleet buyers will build and buy online rather than ask for a quote | The builder gets little use; a quote form matters more | Track builder use vs quote requests for a month after launch; ask the Whisper sales team today |
| WooCommerce can add a whole system to the basket in one click | The builder needs a plugin or custom code | Site owner to confirm: Product Bundles / grouped product, or a small child theme function |
| A Whisper X bought on its own needs a charging base | Single buyers end up without a way to charge | Whisper to confirm whether X ships with a single charger (TBC) |
| Battery life and weight are what buyers compare | We lead with the wrong facts | 5-minute call with 2 to 3 existing customers, or the sales team |

## Next steps
1. Dani reviews the concept.
2. Whisper confirms: Whisper X specs, delivery and returns wording, PayPal pay-in-3, single-unit charging.
3. Site owner fixes the price, specs and zoom on the dev page now; checks whether the builder can be built.
4. `/design-build` in Claude Design.
