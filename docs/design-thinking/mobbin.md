# Mobbin research: product page patterns (web)

_4 Dec 2026 · Mobbin connector, web platform. Picks aren't saved to a Mobbin collection (not requested). Key screens are downloaded to [`mobbin/`](mobbin/) because Mobbin image links expire after 30 days._

Searches:
1. Consumer electronics product detail page with gallery, price and add to cart.
2. Product page with a bundle offer to buy together and save.
3. E-commerce product page with quantity tiers or volume pricing.

## 1. Hardware product page and buy box

| Screen | What works | Borrow |
|---|---|---|
| [Stripe: Terminal hardware](https://mobbin.com/screens/0042b993-12ea-47ab-8e70-7b8f943514c4?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/stripe-terminal-hardware-pdp.jpg)) | Very plain: breadcrumb, title, price, quantity + "Add to cart" on one row, short text, then a clean spec table | The calm spec table, and a "Deliver to" country selector in the header |
| [Apple: HomePod mini buy box](https://mobbin.com/screens/1ef39a52-ca4d-4dbb-aa3a-bbed7532c7d6?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/apple-homepod-buy-box.jpg)) | The price shows the tax included; an optional add-on (AppleCare) sits above the price; three icons under the product: delivery, freebie, returns; "Add another to create a stereo pair" explains quantity as a use; "Get help buying: chat or call" | The tax line, the 3-icon trust row, and quantity explained as a use ("one per guest") |
| [lululemon: bottle product page](https://mobbin.com/screens/68e79cb7-e93f-4aca-9e76-84d9955bdf47?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/lululemon-pdp-pay-later.jpg)) | Gallery arrows + thumbnails; the delivery choice is a radio card; express pay button + main button; "4 payments of $7.00 with Afterpay or Klarna" right under the buttons; SKU in small type | A pay-later line under the button (Whisper's old PayPal pay-in-3), and SKU in small type |

## 2. Bundles, kits and "bought together"

| Screen | What works | Borrow |
|---|---|---|
| [DoorDash: Often bought with](https://mobbin.com/screens/0f193414-0633-4cb5-a372-165bcb0d2315?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/doordash-often-bought-with.jpg)) | A row of small cards with price and a one-tap "Add" each, without leaving the product | One-tap "Add" for compatible accessories (lanyards, cable, mic) |
| [Faire: Frequently bought together](https://mobbin.com/screens/b63d8762-4fba-4834-ac1a-0410ef4d2fac?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) | A product row after the description, with badges | Accessories after the specs, not before |
| [Hers: bundle plan picker](https://mobbin.com/screens/883f4dd8-cdeb-4fae-9c39-17df20367d71?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) | Two large toggle cards ("1 meal/day", "2 meals/day") with the quantity under each, then one button | Big, plain choice cards for "Receiver only" or "Complete system" |

## 3. Quantity and volume pricing

| Screen | What works | Borrow |
|---|---|---|
| [Instacart: size tiles with unit price](https://mobbin.com/screens/48f13b2c-29e9-45bc-9251-79bd7de42b27?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/instacart-size-tiles-unit-price.jpg)) | Each option shows its total **and** its unit price (e.g. $5.19, $0.65/oz) | Show price per guest on the kit total ("€… per guest") |
| [Faire: case quantity](https://mobbin.com/screens/26c94788-659a-49b2-bed5-21713dc5ed71?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/faire-case-quantity.jpg)) | Quantity sold in cases ("Case of 12"); the dropdown shows each multiple with its total | Fit the charging base (30) and bag (60) to the receiver count automatically |
| [Manus: seats stepper with a live total](https://mobbin.com/screens/fd2acdce-308c-4e7c-93c2-0d68ab8b8cee?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/manus-seats-stepper-total.jpg)) | A − 10 + stepper, the derived amounts listed under it, a bold "Total price", then "Contact sales" next to the main button | The pattern for "Build your system": a guest stepper, a list of what's included, the total, plus "Get a quote" next to "Add to basket" |
| [Canva: "How many?" and subtotal](https://mobbin.com/screens/77ac57de-4ba4-4e4b-987b-5740cde5e57a?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) ([image](mobbin/canva-how-many-subtotal.jpg)) | "How many?" as a plain question, a guarantee accordion, then a sticky subtotal + "Continue" at the bottom of the panel | The question wording, and a sticky total bar on mobile |
| [Dollar Shave Club: buy options](https://mobbin.com/screens/66fc7fd9-2942-4584-b7f0-109cba9dbc76?utm_source=claude&utm_medium=ai-assistant&utm_source_platform=mcp) | Radio cards for one-time vs subscription, with a "SAVE 20%" chip | Radio cards (receiver only vs system), but no subscription |

## Patterns to avoid
- **A wall of variant tiles** (PlanetScale-style plan grids). Too much for 15 products.
- **Discount chips that aren't real.** Show "Save X%" only once Whisper confirms volume pricing (TBC).
- **Full-screen modals** for the bundle. Keep it in the page, so the buyer can still read the specs.
