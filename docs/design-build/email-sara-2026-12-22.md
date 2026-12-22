# Email to Sara: open points before development (draft, 22 Dec 2026)

Draft in Italian, ready to paste. It follows the review with Alessio ([`meeting-alessio.md`](meeting-alessio.md)). The tax and invoice parts are questions, not rules: the accountant confirms them.

---

**Oggetto:** Nuovo shop Whisper: le risposte che ci servono prima dello sviluppo

Ciao Sara,

con Alessio abbiamo rivisto il prototipo dello shop. La direzione è approvata. Prima che Simone cominci lo sviluppo ci servono alcune risposte da te e dall'amministrazione: senza, su alcuni punti Simone non può andare avanti.

Prototipo aggiornato, si apre dalla home dello shop:
https://claude.ai/artifact/NqwGck36CJ36kixEQWkgwR

**Cosa è cambiato**
- In home le categorie **Unidirezionale / Bidirezionale** prendono il posto dei "più venduti". Ognuna porta a tutti i prodotti già filtrati.
- In "Tutti i prodotti" ci sono i filtri tecnici: comunicazione (uni/bidirezionale) e portata. I filtri per applicazione (sport, visite in fabbrica…) li valutiamo più avanti.
- Il carrello laterale è più semplice: un solo bottone principale (Checkout). Il **System check** suggerisce cosa manca al sistema: ti chiediamo di confermare che la logica va bene.
- Whisper Y: batteria 160 h.

**1. Whisper Active**
- Whisper Active diventa una **pagina descrittiva**, non più uno shop: i prodotti si comprano nello shop generale. La pagina attuale dello shop Active verrà sostituita.
- Usiamo già adesso il **nuovo brand Whisper Active** su questa pagina? Se sì, ci mandi i file del brand (logo, colori, font)?

**2. Foto e contenuti**
- Le foto attuali dei prodotti non bastano per lo shop. Ci servono foto in alta risoluzione, soprattutto di basi di ricarica, custodia, borse, microfoni e laccetti. Nel frattempo nel prototipo usiamo immagini provvisorie.
- I testi delle pagine prodotto vengono dalla brochure e dal vecchio shop: chi da voi può controllarli?
- Quali sono i nomi ufficiali degli accessori (X-Charge, Y-Charge, Round Bag…)? Forse lo sa il magazzino.

**3. Fisco: IVA, fatture e pagamenti** (per amministrazione o commercialista)
- Vende sempre JustListen Technology Ltd (Malta), anche ai clienti italiani?
- I clienti sono soprattutto aziende, privati o entrambi?
- **IVA:**
  - I prezzi del listino "IVA inclusa" sono calcolati con l'IVA maltese (18%) o italiana (22%)?
  - Per i privati nell'UE siete iscritti all'OSS? In quel caso l'IVA cambia da paese a paese: mostriamo prezzi diversi per paese o un prezzo unico?
  - Per le aziende nell'UE: reverse charge con verifica della partita IVA (VIES)?
  - Fuori UE (Regno Unito, USA, Svizzera…): dazi e IVA d'importazione li paghiamo noi o il cliente alla consegna?
- **Fatture:**
  - Chi le emette (WooCommerce, Odoo, commercialista) e partono in automatico con l'ordine?
  - Ai clienti italiani serve la fattura elettronica (codice SDI o PEC)?
  - Quali dati deve chiedere il checkout?
- **Pagamenti:**
  - Quali metodi accettiamo: carta, PayPal, bonifico, pagamento a 30 giorni per le aziende?
  - Avete già un account Stripe o PayPal intestato a JustListen?
  - Chi gestisce rimborsi e note di credito?
- **Valute:** solo euro o anche altre?

**4. Spedizioni e resi**
- Da dove partono i pacchi (Malta, Italia, più magazzini)? Con quale corriere, e avete tariffe negoziate?
- I ricevitori hanno batterie al litio, che hanno regole di spedizione speciali: con quale corriere le spedite oggi?
- **Costi:** fissi, per peso, per paese, gratis sopra una soglia? Ci serve la tabella.
- **Tempi e paesi:** tempi di consegna per paese, in quali paesi spediamo, e c'è un'opzione express?
- Si può ritirare in sede?
- Chi manda il tracking al cliente?
- **Resi:** entro quanti giorni (per i privati UE almeno 14), chi li paga e a quale indirizzo vanno?
- **Assistenza:** dove vanno mandati i prodotti da riparare in garanzia?

**5. Gestionale (Odoo o altro)**
- Usate Odoo? Quale versione, e per cosa: magazzino, vendite, fatture, CRM?
- Prodotti, prezzi e giacenze nascono in Odoo o nello shop?
- Le giacenze devono passare da Odoo allo shop, così "disponibile" o "esaurito" è automatico? E gli ordini dallo shop a Odoo?
- Esiste già un collegamento tra WooCommerce e Odoo? Chi lo segue (Simone, Danilo, un partner Odoo)?
- I codici prodotto (SKU) sono gli stessi in Odoo e nel listino? In Odoo i kit sono un prodotto unico o righe separate?

**Perché ci serve adesso:** l'IVA decide come mostriamo i prezzi in tutto lo shop. Aziende o privati decide i campi del checkout. Spedizioni e paesi cambiano carrello e riepilogo. Odoo decide se le giacenze si aggiornano da sole. Il checkout dovrebbe restare quello di WooCommerce, personalizzato in parte.

Se preferite, possiamo raccogliere le risposte in un foglio condiviso.

Grazie!
Dani

---

**Before sending:** in the full-page prototype, check that Share gives access with the link (Claude cannot see or change sharing).
