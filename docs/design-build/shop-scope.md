# Shop scope: what the new shop sells

Source: Sara (Whisper, head of marketing), in a chat with Dani on 6 Dec 2026. Her words, in Italian:

> nel nuovo ci sarà la Ws2/ mini sport e accessori (ma nn così con mini visualizzazione) per appunto Sport — solo vendita.
> Per le altre categorie x e y — vendita e rent.

**Name:** the sport range is now called **Whisper Active** (Dani, 7 Dec 2026). The shop area and its categories use that name, not "Sport". Quotes and live-shop names below are left as they were.

Dani's question was whether the new shop needs everything on the live shop, only the Infinity price list Alessio shared, or both. **Answer: both.**

## What this means

| Area | Products | Buy | Rent |
|---|---|---|---|
| **Infinity** (tourism, museums, events, education) | Whisper X, Y, Transmitter, chargers, accessories: the 15 products in the Infinity price list | Yes | Form only for now (`/rent/`); online rent later |
| **Whisper Active** | WS2 (two-way), Mini Sport (one-way) and their accessories, from the live shop | Yes | No, sale only |

"Ma non così con mini visualizzazione": our reading is that the Whisper Active products shouldn't be shown the way the live shop shows them (a plain list with small thumbnails). They should get the new design: proper cards and product pages. **TBC with Sara.**

## What the live shop sells today (checked 6 Dec 2026)

The live WooCommerce shop (`/whisper-store/`) only sells Whisper Active (sport) products, in two categories. Prices incl. VAT. The struck-through list price is shown first; most items are on a Black Friday promo.

**WS2 Bidirectional** (`?product_cat=bidirectional`)

| Product | List price | Promo |
|---|---|---|
| WS2 Promo Kit | from €285.00 | €201.50 |
| WS2 Receiver | €138.00 | €99.00 |
| WS2 Transmitter | €147.00 | €105.00 |
| WS2 Helmet PRO | €39.00 | €19.50 |
| WS2 Helmet | €25.00 | |
| WS2 Helmet PTT | €17.00 | |
| WS2 Earbuds | €21.00 | €9.00 |
| USB fast charger, 10 ports | €54.90 | €45.00 |
| Charging Case | €671.00 | €650.00 |
| Mini USB Charging Cable | €7.30 | |
| Silicon Buds | €5.00 | |
| WS2 Microphone Sponge Covers | €6.10 | |
| Metal Clip Belt | €6.10 | |

**Mini Sport Unidirectional** (`?product_cat=unidirectional`)

| Product | List price | Promo |
|---|---|---|
| Mini Sport Promo Kit | from €250.00 | €169.00 |
| Mini Sport Receiver | €119.00 | €80.50 |
| Mini Sport Transmitter | €132.00 | €92.40 |
| Clip Light Plus Microphone | €21.00 | €8.40 |
| Neck Light Microphone | €35.00 | €20.83 |
| USB fast charger, 10 ports | €54.90 | €45.00 |
| Mini USB Charging Cable | €7.30 | |
| Micro USB Charging Cable | €6.10 | |
| Microphone Sponge Covers | €6.10 | |
| Metal Clip Belt | €6.10 | |

That's 23 listings, about 20 different products (the charger, Mini USB cable and belt are in both).

Rent today is a quote request, not a shop flow: the `/rent/` page has a form with Private or Company, start and end dates, rent type (Daily: half a day to 2 days; Tour: 3 to 30 days; Long rent: 30 days or more) and field (Tourism, Business, Educational).

## Open questions for Sara

1. ~~**Rent in the shop:**~~ **Answered (Sara, 7 Dec):** for now rent stays a request through the form, as on `/rent/` today. Online rent through the shop will come later. **The new shop is sale only for now.**
2. ~~**Rent prices:**~~ Not needed until online rent is planned.
3. ~~**Rent what:**~~ Not needed until online rent is planned.
4. ~~**Whisper Active product data:**~~ **Answered (Sara, 6 Dec):** take prices from the live shop. Each live product page also has specs, a description, what's in the box and photos: all copied into [`whisper-active-products.md`](whisper-active-products.md).
5. ~~**Promo prices**~~ **Answered (Dani, 22 Dec):** use the prices that are live, not the promo ones. Was: should we design with the list price (the Black Friday promo is temporary)? Should the shop show sale prices as a feature?
6. ~~**"Mini visualizzazione":**~~ **Answered (Dani, 22 Dec):** real cards and product pages, as in the prototype's shop home and All products.
7. ~~**Shared accessories:**~~ **Answered (Sara, 6 Dec):** the microphones and all the accessories are different from the Infinity ones. Whisper Active and Infinity accessories stay separate.
8. ~~**Kits:**~~ **Answered from the live shop:** each kit is 1 transmitter + 1, 2, 3, 4, 5, 6 or 10 receivers (WS2 €285 to €1,527; Mini Sport €250 to €1,322, list prices).

## Questions on the e-commerce brief (18 Dec 2026)

The brief ("Brief operativo ecommerce Whisper Infinity", copy in `docs/design-thinking/inputs/ecommerce-brief-it.md`) covers the 15 Infinity products only. Two points to settle with whoever wrote it:

1. **Whisper Active is missing.** Since Sara's message of 6 Dec the shop sells Whisper Active too. Will the brief add categories, attributes and filters for the 20 Active products, or do they stay on the live shop for now?
2. **Top-level categories.** The brief proposes "Radioguide unidirezionali" and "Accessori per radioguide". With Active in the shop, the prototype splits by range first (Infinity / Whisper Active), with the brief's subcategories under Infinity. "Unidirezionali" also doesn't fit Active, because the WS2 is two-way. Which structure should WooCommerce use?

## Feedback and answers from Dani (22 Dec 2026)

On the recap email of 18 Dec. Agreed as designed: sale only (Infinity 15 + Whisper Active 20); rent stays the `/rent/` form; product page layout and tabs; side basket with System check in place of a separate builder.

- **Brand:** keep working in the **current site style**. No 2027 rebrand for now.
- **Shop home:** landing-page style is fine. To consider: organising it by category, **one-way / two-way**. To consider: replacing the **best sellers** section with a one-way / two-way category section.
- **All products:** add **technical filters**, for example one-way / two-way, range, frequency (examples, not a fixed list). Filters by use case (tourism, museums, sport…) may come in a second step.
- **Whisper Active:** it becomes a **descriptive page** on the site; whether that page uses a new brand is a question for Sara. The **Active products are sold in the general shop**, not in a separate one.
- **Whisper Active prices:** the live ones, not the promo.
- **Whisper Y battery:** **160 h** (the site's figure, not the price list's 150 h).
- **Official accessory names** (X-Charge, Y-Charge, Round Bag…): to ask the warehouse.

Still open: the rest of the path (basket page, checkout, confirmation) got no comment; the Active descriptive page's brand (Sara).

## Design impact (to plan once the answers are in)

- **Shop home and categories:** two areas, Infinity and Whisper Active, each with its own categories.
- **Product page:** sale only on every product. X, Y and the Infinity kits get a small "Want to rent instead? Request a quote" link to the rent form, not a Buy / Rent choice. Leave room in the layout for a Buy / Rent choice later.
- **Rent flow:** none in the shop for now. Online rent is a later phase (dates, price, basket); plan it when Sara has rent prices.
- **Online rent, later:** the system builder (guests, guides, charging and bags worked out for you) is parked on the canvas for this. It left the sale flow on 7 Dec 2026, replaced by the System check in the basket; it can become the rent journey once Sara has rent prices (add dates, keep the guests and guides step).
- **Whisper Active product pages:** 20 more products: 10 WS2 (kit and charging case included), 7 Mini Sport (kit included) and 3 sold for both (USB charger, Mini USB cable, belt clip), built on the same template as the Infinity ones. Kits as a "how many receivers" choice (1 to 6 or 10).
