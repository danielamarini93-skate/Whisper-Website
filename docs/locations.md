# Locations page: audit and data request

Checked on 18 Dec 2026 against the live pages [/locations/](https://whisper-system.net/locations/) and [/it/sedi/](https://whisper-system.net/it/sedi/). Giulia (events) wrote to Simone the same day: there are **18 locations**, and some of the details on the site are wrong or missing. This file lists what the page shows now, what's wrong, and what to ask for each location.

## What the live page shows

19 cards, under a heading that says "17 countries":

| # | Card | Address | Contact person | Phone / email |
|---|---|---|---|---|
| 1 | Malta, headquarters | Rocco Apartments, Flat 3, 82 St. Elia Street, St Julian's STJ 1120 | Massimiliano Bisceglia, CEO & founder | shared |
| 2 | Italy, Rome | Via Aurelia 475/477, 00165 Roma | Domenico Bianca | shared |
| 3 | Italy, Palermo | Via Agostino Catalano 88, 90129 Palermo | Valerio Marretta | shared |
| 4 | Italy, Florence | Via Ricasoli 51, 50122 Firenze | Bruno Giergj | shared |
| 5 | Italy, Venice | missing | missing | shared |
| 6 | Jordan, Amman | missing | Ziad Haddad | shared |
| 7 | Israel, Nazareth | Hakativot st. 1, PO Box 1198, Mirkaz Ofer, 17000 Nazareth Illit | Fadi Soussan | shared |
| 8 | "Africa", Morocco | Quartier Administratif, Quartier Al Nasr n. 42, Al Alia imm 6D, Mohammedia | Hakim El-Hachemi | shared |
| 9 | Greece, Athens | 1 Trion Ierarchon, Kaisariani, 16122 "Atene" | Marina Di Croce | shared |
| 10 | France, Paris | 21 Rue de Toul, 75012 "Parigi" | Diego Bonilla | shared |
| 11 | Hungary, Budapest | missing | missing | shared |
| 12 | United Kingdom, London | missing | missing | shared |
| 13 | Netherlands, Amsterdam | missing | missing | shared |
| 14 | Spain, Madrid | missing | missing | shared |
| 15 | Czech Republic, Prague | Legerova 1831/42, 120 00 Prague | Felix Mora Mazza | shared |
| 16 | USA, Miami | 261 Westward Drive, Suite 201, Miami Springs, FL 33166 | Annette Morejon | +1 305 850 5608, usa@ |
| 17 | Canada | "Service provided by Whisper USA" | Annette Morejon | as Miami |
| 18 | Latin America | "Service provided by Whisper USA" | Annette Morejon | as Miami |
| 19 | Iceland, Reykjavík | missing | Valur Heiðar Sævarsson | shared |

"Shared" means +39 347 667 5538 and info@whisper-system.com: the same on 16 cards.

## What's wrong or missing

- **The count doesn't match.** 19 cards (two of them are areas served from Miami), "17 countries" in the heading, 18 locations according to Giulia. We need the final list.
- **No local contacts.** Every card outside the USA has the same Italian mobile number and the general email.
- **7 cards have no address:** Venice, Amman, Budapest, London, Amsterdam, Madrid, Reykjavík.
- **5 cards have no contact person:** Venice, Budapest, London, Amsterdam, Madrid.
- **Headquarters address** reads like a flat ("Rocco Apartments, Flat 3"): confirm it's the address to publish.
- **Morocco** is labelled "Africa" and named after the country, while the address is in Mohammedia.
- **Nazareth Illit** was renamed Nof HaGalil in 2019: confirm the address to use.
- **City names in Italian on the English page:** "Atene", "Parigi". The Palermo and Florence lines also break in odd places.
- **The page promises things it doesn't have:** "Filter by region or search by city", but there's no search or filter.
- **Missing on every card** (fields in the redesign's card template, `docs/copy/website-copy-en.md`, "Office card template"):
  - type of location (headquarters, sales office, rental point, partner);
  - services;
  - opening hours;
  - a "Get directions" link.
- **Phone numbers aren't clickable** (no `tel:` links); only the emails are links.

## What to ask for each location

1. **Name** as it should appear: city and country, in EN and IT. Region for the filter (Europe, Middle East and Africa, Americas, Asia-Pacific).
2. **Type:** headquarters, own office, partner or distributor, rental point, or an area served by another office (as Canada from Miami).
3. **Address** in full, with postcode, if it can be published. If the office has no public address (a home office), say so and we show the city only.
4. **Contact person:** name and role, with their OK to publish their name.
5. **Phone and email:** local or direct ones if they exist; otherwise say which shared ones to use. WhatsApp if they use it.
6. **Services:** sale, rental, kit delivery and collection, technical assistance, events.
7. **Opening hours** or availability, and the languages spoken.
8. **Area covered:** which cities or countries it serves.
9. **Optional:** a Google Maps link, a photo of the office or the person.

Plus, once for the whole page: the final list of 18 (what to add or remove compared with the 19 cards), the number of countries to claim, and who signs off the data.

## Sheet and redesign draft (18 Dec 2026)

- **Data sheet for Giulia:** https://claude.ai/artifact/7G71raL7z3PNekNS38MgJb. One row per location, already filled with what the live page shows, a status (to fill, to check, confirmed, remove), and a column for each field above. A second sheet holds the questions for the whole page; a third explains how to fill it in. Private until Dani shares it.
- **Redesign draft:** https://claude.ai/artifact/SeyeDSUGmn2sGQWbEmgMSa. Built with the 2027 UI Kit: light hero with the ear-point as the page's one red touch, a Carbone headquarters card, search by city or country, region filters (Europe, Middle East and Africa, Americas), and cards that show a field only when there is data. Locations with no direct contact get one "Contact through headquarters" link instead of the shared number. Canada and Latin America become a note on the Miami card. Uses today's data (17 locations plus the headquarters), to be updated from the sheet.

## Current site branding (18 Dec 2026)

The redesign draft now uses the current site's look, not the 2027 identity, because the rebrand is on hold (Dani, 18 Dec 2026):
- header and footer copied from the live site (the same as the shop prototype), with shop links pointing to the live store;
- the 2026 UI Kit (Geist, teal accents, Lucide icons, 14px corners) in place of Rubik, Avorio and the ear-point;
- the 2027 ear-point and listening waves removed.

Content, search and filters are unchanged.

