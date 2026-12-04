# Design build plan: shop product page + system builder

_Stage 2 of 3 (design thinking → **design build** → design review) · 5 Dec 2026 · Status: **waiting for Dani's OK**_

**Inputs:**
- [`../design-thinking/summary.md`](../design-thinking/summary.md), including Dani's feedback of 5 Dec;
- the [concept](https://claude.ai/artifact/PGUhTzjrTKZMvtJk63A5eN);
- the [Whisper UI Kit](https://claude.ai/artifact/9Qg4axyQyZoYDvsheAM6wE);
- [`live-nav.md`](live-nav.md).

## What changes from the concept (Dani's feedback)
- **The product page is more of a shop page and more minimal:**
  - gallery + buy box above the fold: title, one line, price incl. VAT, quantity, "Add to basket";
  - one quiet link: "Need a whole system? Build it";
  - a single trust line;
  - **specs, in the box, delivery and returns, documents and FAQ** move into accordions;
  - compatible accessories in one row at the end.
- **"Build your system" moves to its own step** (step 2, between the product page and the basket):
  - a **mix-and-match table** of every product, with a quantity per row;
  - **kit presets** (Whisper X standard, Whisper X UV-C, Whisper Y) that fill the table;
  - a "how many guests?" helper;
  - a running total and "Add all to basket".
- **Navigation** copied from the live site (utility bar + main bar + dropdowns + "Get your Whisper" card).

## Screens and states, in order (phone first, then desktop)
- [ ] **1. Product page: Whisper X (receiver)**
  - **States:** default; accordion open; added to basket (side basket open, with "Complete your system →"); on sale (crossed-out price); out of stock (TBC copy).
- [ ] **2. System builder (step 2)**
  - **States:** empty, or started from Whisper X with 1 receiver; kit preset applied (e.g. 30 guests, X standard); over 60 receivers ("Get a quote" prompt).
- [ ] **3. Side basket** (after "Add all to basket")
- [ ] **4. Template check:** the product page as the **Infinity transmitter** and as one **accessory** (charging base), to prove the template.
- [ ] **5. Header:** the live navigation, desktop open states (Technology dropdown, "Get your Whisper" card) and the mobile side menu.

**Breakpoints:** phone 390 px and desktop 1440 px. Tablet follows from the fluid layout and isn't designed separately (TBC).

## Tools and skills
- **Claude Design:** a canvas from the Design type with the **Whisper UI Kit installed**, so its tokens, Theme menu and components are live. One artboard per screen and breakpoint.
- **`bencium-controlled-ux-designer`:** keeps the work consistent and inside the system.
- **`frontend-design`:** only for the system builder table, the one new pattern.
- **`unslop`:** a polish pass once all screens are built.
- **Motion:** minimal (accordion, side basket slide), with reduced motion respected.
- **Accessibility as we go:**
  - 4.5:1 contrast, 44 px targets, visible focus;
  - real buttons and labels;
  - the axe findings from the audit fixed by design: no zoom block, no #999 on #333.

## New components (proposed as UI Kit additions, not one-offs)
- **ProductBuyBox:** gallery, price, quantity, button, trust line.
- **SystemBuilderTable:** product rows, quantity stepper, line total, kit presets, summary.
- **SideBasket:** line items, subtotal, "Complete your system".

## Open questions
1. **Breakpoints:** are phone + desktop enough, or do you want tablet too?
2. **Done means:**
   - screens to present to the client;
   - a clickable prototype (product page → builder → basket);
   - or a developer hand-off for the site owner (component notes plus WooCommerce mapping)?
3. **Nav proposal:** OK to add a shop link for the Infinity range (see `live-nav.md`), or copy the live nav exactly?
4. **Dark theme:** design it too, or light only for now? The live site is light.
5. **Copy:** I draft it from the brief and price list as we go (TBC items stay marked). OK?
