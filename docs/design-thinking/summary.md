# Design thinking summary: shop product page template

_4 Dec 2026 · Concept: https://claude.ai/artifact/PGUhTzjrTKZMvtJk63A5eN (private until shared) · Source: [`concept/`](concept/)_

## The problem
The new dev page for Whisper X sells one receiver at the wrong price (€459 instead of €90), with specs that contradict the brief. It never tells a buyer that a group also needs a transmitter, charging and a bag. Most of what the old store did to help people buy is gone: kits, "you're only buying a receiver", trust lines, pay-in-3, gallery, manuals.

## Key insights
1. **Buyers buy systems.** Every competitor sells "1 transmitter + N receivers", and Whisper's own price list defines three kits. A lone receiver is the exception: a replacement or a top-up. ([competitors](competitors.md))
2. **The old store solved real problems** that the new page dropped. The audit lists 16 things it did; 13 of them are missing on the dev page. ([audit](audit.md))
3. **The real gap is working out what you need.** Competitors force fixed kit sizes. Nobody turns a group size into a complete, priced list. ([competitors](competitors.md), [Mobbin](mobbin.md): Manus seat stepper, Canva "How many?", Instacart unit price)
4. **Mixing X and Y in one group is unique to Whisper,** and it's buried in the price list.
5. **The facts that sell are practical:** 35 h of battery life, 26 g, 1 h to charge, 100 m. They belong next to the price, not in a table at the bottom.

## Direction
- **Two paths at the top: "Receivers only" or "A complete system".** Single buyers get a stepper, a compatibility note with a one-tap "add a transmitter for €130", and the button. Fleet buyers go to the builder.
- **"Build your system":**
  - **Inputs:** guests, receiver type (X or Y), guides, charging (base, UV-C case or none) and essentials.
  - **Output:** a live, itemised list priced incl. VAT, with SKUs, the total and the price per guest.
  - **Actions:** "Add system to basket", plus "Get a quote" and "Rent instead" for big or pre-approved orders.
  - **Logic:** follows the price list's kits. One base or UV case per 30 receivers, one bag per 60, and a clip mic, USB-C cable and adapter per transmitter. The UV case is for Whisper X only.
- **The trust layer comes back,** in UI Kit style: shipping, warranty and lifetime support, right of withdrawal, pay-in-3 (TBC) and payment methods.
- **Proof, compare, specs, documents, compatible accessories, FAQ and a dark quote band,** in that order.
- **Built on the UI Kit:** Geist, the teal gradient highlight once, grey-to-black product stage, pill buttons, light and dark themes.

## What the concept shows
- Whisper X with real prices and specs from the price list and the brief.
- A working builder: for example, 30 guests on Whisper X come to €3,241.00 incl. VAT (€108.03 per guest).
- **Template notes** (the toggle at bottom left). They mark which WooCommerce field or attribute feeds each block, so the same layout covers all 15 products.
- Phone layout, with a sticky price and "Add to basket" bar once the buy box scrolls away.

## How the template adapts

| Block | Receiver (X, Y) | Transmitter | Accessory (base, case, bag, mic, cable, lanyard) |
|---|---|---|---|
| Key facts (4) | Battery life, weight, range, charge time | Battery life, weight, range, microphone | Capacity or fit, size, weight, connection |
| Needs note | "Receives only; needs an Infinity transmitter" | "Talks to X and Y receivers; add receivers" | "Fits Whisper X" (from the "Compatible with" attribute) |
| Two paths | Shown | Shown ("Transmitters only" or "A complete system") | Hidden: stepper only |
| System builder | Shown, preset to this receiver | Shown, preset to 1 guide | Hidden |
| Compare table | Shown | Shown | Hidden |
| Accessories | Compatible items | Microphones, base, cable | Products it fits |

## Hallmark check
`sloplint` ends at 3 FAIL, 6 WARN and 2 recorded waivers.

**The 3 FAILs are kept on purpose.** They're where Hallmark's floor clashes with the Whisper UI Kit:
- **Uppercase button labels** (2 FAILs: the main buttons and the accessory "Add" buttons). The kit's buttons are 13px uppercase; letter spacing is reduced to 0.04em.
- **"SKU RX/XS" in capitals.** Product codes are real identifiers buyers reorder by.

Dani to decide: keep the kit rule, or change the kit to sentence-case buttons.

**The 2 waivers** are the kit's gradient highlight on one heading, which covers two rules (gradient text and an accented word).

**The 6 WARNs are judgement calls:**
- the page is long, as product pages are;
- the kit's round icon wells;
- three equal benefit cards;
- dark-surface heuristics that are false alarms.

## Still TBC
- Shipping, returns wording, pay-in-3, box contents, single-unit charging for X.
- Real photos and the video poster.
- Volume pricing.
- Whether the site owner can add a whole system to the basket in one click: a plugin or a child theme function.

## Next steps (ranked)
1. **Dani reviews the concept:** what to keep, change or drop.
2. **Site owner, now:** correct the price to €90 and the specs; remove `maximum-scale=1`; fix the schema SKU.
3. **Whisper:** answer the TBC list above.
4. **Site owner:** confirm the multi-product add to basket, or pick a plugin.
5. **`/design-build`:** the real screens in Claude Design, on the UI Kit. Mobile and desktop, for a receiver, the transmitter and one accessory.

## Dani's feedback on the concept (5 Dec 2026)
- **Keep "Build your system", but not on the product page.** It becomes its own step between the product page and the basket, or step 2 of the shop: a table where you mix and match products and kits.
- **The product page becomes more of a shop page and more minimal.** Technical detail goes into accordions; the buying experience should feel seamless.
- **Navigation:** copy it from the live site (whisper-system.net). The current menu is recorded in `docs/design-build/live-nav.md`.
- **Next:** `/design-build`.
