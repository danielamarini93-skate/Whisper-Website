# Design thinking plan: shop product page

_Stage 1 of 3 (design thinking → design build → design review) · Started 4 Dec 2026 · Status: approved by Dani 4 Dec 2026 (prices incl. VAT; other questions TBC); done; Dani reviewed the concept on 5 Dec 2026 (feedback in summary.md)_

## What we're designing

A **product page template** for the Whisper online shop (WooCommerce + BeTheme), worked out on **Whisper X** and reused for all 15 products: the receivers, the transmitter and the accessories.

- **Current page:** https://www.cooldesign.cloud/whisper-dev/prodotto/whisper-x/ (the site owner's dev site)
- **Language:** English only for now.
- **Buyers:** anything from one radio guide to many units.
- **Prices:** from the price list (`Whisper_Infinity_Listino_Prezzi_IT_2.pdf`) and the e-commerce brief (`Brief_operativo_ecommerce_Whisper_Infinity.docx`). Whisper X is €90; the €459 on the dev page is a mistake.
- **Constraints:** WooCommerce on BeTheme; follow the [Whisper UI Kit](https://claude.ai/artifact/9Qg4axyQyZoYDvsheAM6wE) and stay in line with the rest of the site, with some room for creativity.

## Steps

Each step lists what it produces and where it's saved.

- [x] **1. Inputs saved:** the e-commerce brief and price list, as Markdown in `docs/design-thinking/inputs/`, so the repo holds the source facts.
- [x] **2. Brief:** `docs/design-thinking/brief.md` (dani-studio template). Unknown facts are marked TBC.
- [x] **3. Preliminary audit of the current Whisper X page** (the review Dani asked for):
  - a UX heuristic review;
  - accessibility (WCAG 2.2 AA spot check);
  - SEO and performance basics;
  - the page's content checked against the brief and price list.

  Each point is labelled *observed / data / recommendation*, ranked by impact. Saved to `docs/design-thinking/audit.md`, with screenshots in `docs/design-thinking/audit/`.
- [x] **4. Competitor analysis:** 5 radio guide shops plus 2 best-in-class product pages from other sectors (list below). Saved to `docs/design-thinking/competitors.md`.
- [x] **5. Mobbin research** (web): product detail pages for hardware, bundles and quantity or volume pricing, and accessory cross-sell. Picks aren't saved to a Mobbin collection unless Dani asks. Saved to `docs/design-thinking/mobbin.md`.
- [x] **6. Proto-personas:** 3, not based on real research, with what to check listed. Saved to `docs/design-thinking/personas.md`.
- [x] **7. Strategy:** `docs/design-thinking/strategy.md` (dani-studio template).
- [x] **8. Summary:** `docs/design-thinking/summary.md`. It covers the problem, the key insights, the direction and what the concept shows.
- [x] **9. Quick HTML concept:** the Whisper X page as the template, mobile first, in UI Kit style. Published as an artifact; source in `docs/design-thinking/concept/`.
- [x] **10. Hand-over:** update `CLAUDE.md`, open a PR, and give a ranked next-steps list. The next step is Dani's concept review, then `/design-build` in Claude Design.

## Research choices (approved)

Added at Dani's request: **an inventory of the old store** (whisper-system.net/whisper-store), so nothing it does is lost. It's in `audit.md`.

**Competitors:**

| Shop | Why |
|---|---|
| Sennheiser (tourguide range) | Category leader, premium |
| Vox Tour Guide Systems | Direct competitor in Italy and the EU tourism market |
| Okayo | Volume B2B, systems sold as kits |
| Axitour (AXIWI) | Modern product pages and rental |
| Retekess | Budget, Amazon-style, sells single units and packs |
| Apple (AirPods product page) | Best-in-class hardware product page |
| Shure or Bose shop | Best-in-class audio accessories and cross-sell |

**Mobbin searches (web):** electronics product detail page; quantity or volume pricing; product bundle or kit builder; accessories cross-sell; product comparison table.

**Proto-personas:**
1. A freelance tour guide buying 1 to 5 units.
2. A tour operator or venue buying a fleet of 20 to 60 receivers, a transmitter and a charging base.
3. A museum or company procurement buyer who needs specs, invoices and a quote.

**Depth:** thorough, but done in one working session.

**Not included:**
- Hallmark's brand-truth step, because the UI Kit already holds the brand facts.
- A full SEO audit, because the dev site is set to noindex. Basics only.

## Open questions and assumptions

- TBC: shipping countries, delivery times and costs (the page says "Delivery worldwide").
- TBC: VAT display, B2C (incl. VAT) or B2B (excl. VAT). The price list doesn't say.
- TBC: are volume discounts or kits offered? The brief says kits are treated as related products, not their own items.
- TBC: do reviews exist? The current page shows "Reviews 0".
- TBC: real product photos and video. The current page has one image and an empty video block.
- Assumption: Whisper X specs come from the brief: 35 h battery life, magnetic base charging in 1 h, 100 m range, 26 g. The dev page differs; see the audit.
