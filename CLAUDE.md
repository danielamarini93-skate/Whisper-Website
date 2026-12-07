# Whisper website — project memory

How Dani works (process, principles, GitHub routine) lives in the `dani-studio` repo. This file holds **Whisper facts only**. Anything worth remembering about this project goes here or in `docs/`, and is committed.

## The client

- **JustListen Technology Ltd**, brand **Whisper**: wireless radio guide systems for tour guides, museums, events, education and sport. The sport range is branded **Whisper Active** (it replaces "Sport" as a name, Dani, 7 Dec 2026). "We invented the radio guide in 1999."
- **Where they're based:** Malta (confirmed by Dani, 6 Dec 2026). JustListen Technology Ltd, St Julian's, Malta, VAT MT19257407. The site copy's "engineered in Italy" line is TBC: keep it only if the client confirms it.
- **Live site:** [whisper-system.net](https://whisper-system.net/), on WordPress + **BeTheme** (BeBuilder, header, mega menu and side menu templates), WPML (EN/IT), Contact Form 7, the Readabler accessibility plugin and WooCommerce.
- **What Dani does:** design only. Pages are designed as Claude artifacts, and Dani supplies the UI Kit and the BeTheme child theme.
- **Who owns the site:** someone else (TBC: name and role) owns the live site and any staging copy, and does the WordPress work. Dani doesn't install, configure or test anything on the site. Hand-offs go to the site owner: the child theme zip, the UI Kit's **WordPress + BeTheme** section and a list of what to check.

## Design system

**Whisper UI Kit:** https://claude.ai/artifact/9Qg4axyQyZoYDvsheAM6wE

It holds the tokens, the brand book, 23 components and all assets. Its **WordPress + BeTheme** section explains how to build each component on the site.

## Brand decisions (final)

- **Type:** Geist, weights 300–600.
- **Colour:** teal is the main colour, used as a gradient on highlight words and icons: #1F5256 → #35949A on white, #2A9A9F → #8AF3F4 on black.
- **Depth:** grey-black gradients for dark surfaces (#2E2E2E → #050505). Primary buttons: black to a very dark teal (#000 → #0C3134 → #1A4F53; Dani, 7 Dec 2026, in the shop and the UI Kit). Outline buttons stay outlines on hover: a light tint, never a fill.
- **Red #E52226:** one small touch per view only (the mark on the i).
- **Buttons:** pill shape, 13px uppercase label, trailing arrow. Every CTA on a dark card is an outline; a teal fill is for the hero CTA only.
- **Icons:** Lucide line icons in the teal gradient, on a grey #F4F4F4 square or circle.
- **Accessibility:** 16px body text, a teal focus ring, 44px tap targets, pinch-zoom allowed, 4.5:1 text contrast.

Full detail: [`docs/PROJECT-BRIEF.md`](docs/PROJECT-BRIEF.md) and the UI Kit's brand book.

## Where things are

| What | Where |
|---|---|
| Project brief: navigation, homepage structure, open items | [`docs/PROJECT-BRIEF.md`](docs/PROJECT-BRIEF.md) |
| Every design, study and audit (artifact links) | [`docs/artifacts.md`](docs/artifacts.md) |
| Website copy, EN and IT (source) | [`docs/copy/`](docs/copy/) |
| BeTheme child theme, snippets, demo | [`wordpress/betheme-child-whisper/`](wordpress/betheme-child-whisper/README.md) |
| Shop product page: design thinking (audit, research, strategy, concept) | [`docs/design-thinking/`](docs/design-thinking/summary.md) |
| Shop: design build (plan, live nav, summary, canvas link) | [`docs/design-build/`](docs/design-build/summary.md) |
| Process outputs still to come | `docs/design-review/` |

## Status (8 Nov 2026)

- **Moved to a new Claude account:**
  - all 36 pages and the homepage audit, republished with links between pages repointed;
  - the UI Kit, rebuilt with its images re-uploaded.
- **Website copy (EN and IT):** read-only pages, built from `docs/copy/*.md`. The Markdown is the version to edit; republish the pages after changes.
- **Child theme:** written, but not yet installed or tested in WordPress. Installing it on staging is the site owner's job, not Dani's.
- **Shop (WooCommerce), started 4 Dec 2026:**
  - one product page template for all 15 products, worked on Whisper X, English only;
  - prices incl. VAT, from the price list in `docs/design-thinking/inputs/`;
  - design thinking done; concept: https://claude.ai/artifact/PGUhTzjrTKZMvtJk63A5eN;
  - design build done: Claude Design canvas https://claude.ai/artifact/YPGJk3ZEvCXHS334QPjB8g (product page, system builder step, side basket, template checks, header and footer copied from the live site; phone + desktop, light only). Live prototype, pages linked, full window: https://claude.ai/artifact/2GnzxQx76LoXczP1k5wPfb (a copy: keep it in step with the canvas). See `docs/design-build/summary.md`;
  - **scope widened (Sara, 6 Dec):** the new shop is **sale only** for now: Infinity (X, Y and accessories) and Whisper Active (WS2, Mini Sport and accessories, from the live shop). Rent of X and Y stays a request form (`/rent/`) for now; online rent in the shop comes later (Sara, 7 Dec). Questions for Sara are in `docs/design-build/shop-scope.md`, and the 20 Whisper Active products (prices, specs, what's in the box) in `docs/design-build/whisper-active-products.md`. Whisper Active accessories are all different from the Infinity ones;
  - **7 Dec:** the separate system builder left the sale flow (parked for the rent journey); a System check in the side basket and basket replaces it. Shop home has no hero; All products shows Infinity and the 20 Whisper Active products (linking to the live shop for now);
  - next: plan the Whisper Active area (Sara still to confirm list vs promo prices and "mini visualizzazione"); Dani's review of the canvas, then `/design-review`.

  The dev page's €459 price is a mistake: Whisper X is €90.
- **Open items** (copy to check, quote attribution, live-site fixes): see the brief.

## Repository

- **Default branch:** `main`, the only long-lived branch. Work happens on short branches merged by pull request.
