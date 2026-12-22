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

It holds the tokens, the brand book, 26 components and all assets. **Rebuilt to the 2027 identity on 8 Dec 2026 (version 7):**
- Avorio, Grafite, Red Whisper and Carbone tokens, plus the Whisper Active palette;
- Rubik and Nunito Sans; Phosphor Light icons;
- the new logo, the ear-point (`EarPoint`) and the listening waves (`Waves`);
- a Whisper Active section with its lockup and `ActiveCard`.

The 2027 logo and Active lockup are traced from the PDFs; the agency's master SVGs are TBC. Its **WordPress + BeTheme** section describes the 2027 target; the child theme still ships the 2026 look until it is rebuilt.

## Brand decisions (new identity, adopted 8 Dec 2026)

> **On hold (Dani, 18 Dec 2026): no rebrand for now.** New designs use the current site's look: the 2026 UI Kit (Geist, teal, Lucide) and the header and footer copied from the live site, as in the shop prototype. The 2027 identity below stays documented for later.

The 2027 brand book replaces the Geist, teal and Lucide brand (Dani, 8 Dec 2026). Full detail: [`docs/brand/whisper-2027.md`](docs/brand/whisper-2027.md) and, for sport, [`docs/brand/whisper-active.md`](docs/brand/whisper-active.md). The UI Kit is rebuilt (8 Dec 2026); the shop and the child theme are next.

- **Logo:** the wordmark with rounded corners, in Grafite, with the red **ear-point** on the i. The ear-point alone is the symbol (favicon, bullets, status).
- **Colour:**
  - Grafite #303030 for text (it replaces black), Avorio #F4F3F0 for the page, Red Whisper #B71919 as the accent;
  - Carbone #221F20 for dark bands, Nebbia #E6E5E2 for cards, Cenere #8A8784 for lines and inactive elements, Glow #6FD3EA for "on / listening" (digital, on dark only);
  - **no teal**.
- **Red:** at most 5% of any surface, with one red touch per view (the ear-point, one label or one highlight). The site follows this rule, not the red buttons in the book's website mock-ups (Dani, 8 Dec 2026).
- **Type:** Rubik for headings (Medium) and Nunito Sans for text (400, 600).
- **Buttons:** pill shape, 13px uppercase label, trailing arrow. Primary is Grafite with an Avorio label; outlines stay outlines on hover.
- **Icons:** Phosphor Light in Grafite, on a Nebbia circle or square.
- **Corners:** none sharp. 8px fields, 16px cards, 32px panels, pill buttons.
- **Claim:** "Listen closer." (Dani, 8 Dec 2026).
- **Whisper Active** has its own identity, used for Active products in the shop (Dani, 8 Dec 2026):
  - the old black wordmark plus a pixel ACTIVE;
  - Active Red #E93920, Night Black #040606 and white;
  - Barlow Condensed, Inter and Space Mono.
- **Accessibility:**
  - unchanged rules: 16px body text, 44px tap targets, pinch-zoom allowed, 4.5:1 text contrast;
  - focus ring: Grafite on light, Glow on dark;
  - Cenere fails as a text colour (3.2:1), so captions use #67635F (proposed);
  - white on Active Red is 4.14:1, so buttons use #D0301A or a black label (proposed).

## Where things are

| What | Where |
|---|---|
| Project brief: navigation, homepage structure, open items | [`docs/PROJECT-BRIEF.md`](docs/PROJECT-BRIEF.md) |
| Every design, study and audit (artifact links) | [`docs/artifacts.md`](docs/artifacts.md) |
| Website copy, EN and IT (source) | [`docs/copy/`](docs/copy/) |
| BeTheme child theme, snippets, demo | [`wordpress/betheme-child-whisper/`](wordpress/betheme-child-whisper/README.md) |
| Brand books (2027 masterbrand, Whisper Active), summarised | [`docs/brand/`](docs/brand/whisper-2027.md) |
| Shop product page: design thinking (audit, research, strategy, concept) | [`docs/design-thinking/`](docs/design-thinking/summary.md) |
| Shop: design build (plan, live nav, summary, canvas link) | [`docs/design-build/`](docs/design-build/summary.md) |
| Locations page: audit of the live page, what to ask for each location | [`docs/locations.md`](docs/locations.md) |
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
  - **22 Dec:** Dani's answers on the recap (current style, technical filters, one-way / two-way on the shop home, Whisper Y 160 h, Active sold in the general shop, live prices): see `docs/design-build/shop-scope.md`;
  - **22 Dec, review with Alessio** (`docs/design-build/meeting-alessio.md`): direction approved; Whisper Active becomes a descriptive page, not a shop; simplify the side basket; checkout stays WooCommerce; Simone builds, nothing starts before the mock-up is confirmed;
  - next: plan the Whisper Active area (Sara still to confirm list vs promo prices and "mini visualizzazione"); Dani's review of the canvas, then `/design-review`.

  The dev page's €459 price is a mistake: Whisper X is €90.
- **Open items** (copy to check, quote attribution, live-site fixes): see the brief.

## Repository

- **Default branch:** `main`, the only long-lived branch. Work happens on short branches merged by pull request.
