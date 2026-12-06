# Shop scope: what the new shop sells

Source: Sara (Whisper, head of marketing), in a chat with Dani on 6 Dec 2026. Her words, in Italian:

> nel nuovo ci sarà la Ws2/ mini sport e accessori (ma nn così con mini visualizzazione) per appunto Sport — solo vendita.
> Per le altre categorie x e y — vendita e rent.

Dani's question was whether the new shop needs everything on the live shop, only the Infinity price list Alessio shared, or both. **Answer: both.**

## What this means

| Area | Products | Buy | Rent |
|---|---|---|---|
| **Infinity** (tourism, museums, events, education) | Whisper X, Y, Transmitter, chargers, accessories: the 15 products in the Infinity price list | Yes | Yes |
| **Sport** | WS2 (two-way), Mini Sport (one-way) and their accessories, from the live shop | Yes | No, sale only |

"Ma non così con mini visualizzazione": our reading is that the sport products shouldn't be shown the way the live shop shows them (a plain list with small thumbnails). They should get the new design: proper cards and product pages. **TBC with Sara.**

## What the live shop sells today (checked 6 Dec 2026)

The live WooCommerce shop (`/whisper-store/`) only sells sport products, in two categories. Prices incl. VAT. The struck-through list price is shown first; most items are on a Black Friday promo.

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

1. **Rent in the shop:** should people rent X and Y online (choose dates, see a price, pay), or is "Rent" a quote request like the `/rent/` form today?
2. **Rent prices:** if rent is online, what are the prices (per day, per tour, long rent; per device or per kit) and is there a deposit?
3. **Rent what:** single devices, ready-made kits, or both?
4. **Sport product data:** is there a price list and product sheets (specs, images, what's in the box) for WS2 and Mini Sport, like the Infinity one?
5. **Promo prices:** should we design with the list price (the Black Friday promo is temporary)? Should the shop show sale prices as a feature?
6. **"Mini visualizzazione":** does it mean the small thumbnails on the live shop, or something else?
7. **Shared accessories:** are the sport microphones (Clip Light Plus, Neck Light) and cables different from the Infinity ones (Clip Microphone, Neck Microphone, USB-C cable)?
8. **Kits:** the WS2 and Mini Sport promo kits say "from": what are the options?

## Design impact (to plan once the answers are in)

- **Shop home and categories:** two areas, Infinity and Sport, each with its own categories.
- **Product page:** a Buy / Rent choice on X and Y products (and the builder), and a "Buy only" sport version.
- **Rent flow:** depends on question 1. Either a date picker and price in the basket, or a short quote form that goes from the product page to the sales team.
- **Sport product pages:** about 20 more products, built on the same template as the Infinity ones.
