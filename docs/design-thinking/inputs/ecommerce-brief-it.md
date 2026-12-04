**WHISPER \| ECOMMERCE**

Catalogo ecommerce e tassonomia WooCommerce

# 1 Riepilogo catalogo

| **Prodotto**                                    | **SKU web**      | **Prezzo** | **Categoria proposta**                              |
|-------------------------------------------------|------------------|------------|-----------------------------------------------------|
| Ricevitore Whisper X                            | RX/XS            | € 90,00    | Radioguide unidirezionali / Ricevitori              |
| Ricevitore Whisper Y                            | RX/YS            | € 90,00    | Radioguide unidirezionali / Ricevitori              |
| Trasmettitore Infinity                          | TX/INF           | € 130,00   | Radioguide unidirezionali / Trasmettitori           |
| Base di ricarica Whisper X                      | CH/RX/XS         | € 350,00   | Accessori per radioguide / Ricarica e sanificazione |
| Base di ricarica Whisper Y                      | CH/RX/Y          | € 350,00   | Accessori per radioguide / Ricarica e sanificazione |
| Base di ricarica TX                             | CH/TX/X          | € 260,00   | Accessori per radioguide / Ricarica e sanificazione |
| Valigia ricarica e sanificazione UV-C Whisper X | TK/UV/RX/XS      | € 490,00   | Accessori per radioguide / Ricarica e sanificazione |
| Borsa da trasporto Travel Kit                   | TKBAG            | € 35,00    | Accessori per radioguide / Borse e trasporto        |
| Microfono Light Plus Clip                       | CLIPV4           | € 15,00    | Accessori per radioguide / Microfoni                |
| Microfono ad archetto                           | NECK-V4          | € 29,00    | Accessori per radioguide / Microfoni                |
| Cavo USB Type-C                                 | USBTYC           | € 5,00     | Accessori per radioguide / Alimentazione e cavi     |
| Adattatore USB doppio nero                      | CH/USB/DUAL-BLCK | € 6,00     | Accessori per radioguide / Alimentazione e cavi     |
| Laccetto tubolare per ricevitori                | LAN/RX/X-V1      | € 1,50     | Accessori per radioguide / Laccetti                 |
| Laccetto silicone per TX e RX Infinity          | LAN/TX/INF       | € 1,80     | Accessori per radioguide / Laccetti                 |
| Laccetto PVC con logo Whisper                   | LN/RX/MN/PVC     | € 1,50     | Accessori per radioguide / Laccetti                 |

Perimetro: 15 prodotti. Esclusi i prodotti “Prossimamente”; i kit sono trattati come prodotti correlati, non come articoli autonomi.

# 2 Ipotesi categorie WooCommerce

| **Categoria padre**       | **Sottocategoria**       | **Prodotti**                          |
|---------------------------|--------------------------|---------------------------------------|
| Radioguide unidirezionali | Ricevitori               | Whisper X; Whisper Y                  |
| Radioguide unidirezionali | Trasmettitori            | Trasmettitore Infinity                |
| Accessori per radioguide  | Ricarica e sanificazione | Basi X, Y e TX; valigia UV-C          |
| Accessori per radioguide  | Microfoni                | CLIPV4; NECK-V4                       |
| Accessori per radioguide  | Alimentazione e cavi     | USBTYC; CH/USB/DUAL-BLCK              |
| Accessori per radioguide  | Borse e trasporto        | TKBAG                                 |
| Accessori per radioguide  | Laccetti                 | LAN/RX/X-V1; LAN/TX/INF; LN/RX/MN/PVC |

# 3 Ipotesi attributi e filtri

## 3.1 Attributi globali

| **Attributo**        | **Valori previsti**                                                                              | **Uso come filtro** |
|----------------------|--------------------------------------------------------------------------------------------------|---------------------|
| Compatibilità        | Whisper X; Whisper Y; Trasmettitore Infinity; Universale USB-C                                   | Sì, accessori       |
| Tipo dispositivo     | Ricevitore; Trasmettitore; Accessorio                                                            | No                  |
| Modalità di ricarica | Magnetica; USB-C; Base dedicata                                                                  | No al lancio        |
| Modalità di ascolto  | Auricolare integrato; Uscita 3,5 mm                                                              | No al lancio        |
| Funzione             | Ricezione; Trasmissione; Ricarica; Sanificazione; Audio; Alimentazione; Trasporto; Indossabilità | Facoltativo         |
| Capacità             | 20; 30; 60 dispositivi                                                                           | Facoltativo         |

## 3.2 Filtri per archivio

| **Archivio**                   | **Filtri**                            |
|--------------------------------|---------------------------------------|
| Radioguide unidirezionali      | Nessuno al lancio                     |
| Accessori per radioguide       | Compatibile con + sottocategoria      |
| Ricarica e sanificazione       | Compatibile con; Capacità facoltativa |
| Altre sottocategorie accessori | Compatibile con                       |

## 3.3 Assegnazione attributi per prodotto

| **SKU**          | **Tipo**      | **Compatibile con**              | **Funzione**                       | **Dato discriminante**                         |
|------------------|---------------|----------------------------------|------------------------------------|------------------------------------------------|
| RX/XS            | Ricevitore    | TX/INF                           | Ricezione                          | Auricolare integrato; ricarica magnetica; 35 h |
| RX/YS            | Ricevitore    | TX/INF                           | Ricezione                          | Uscita 3,5 mm; USB-C; 150 h                    |
| TX/INF           | Trasmettitore | RX/XS; RX/YS                     | Trasmissione                       | Microfono integrato/esterno; USB-C; 80 h       |
| CH/RX/XS         | Accessorio    | RX/XS                            | Ricarica                           | 30 dispositivi; magnetica                      |
| CH/RX/Y          | Accessorio    | RX/YS                            | Ricarica                           | 30 dispositivi; USB-C                          |
| CH/TX/X          | Accessorio    | TX/INF                           | Ricarica                           | 20 dispositivi; USB-C                          |
| TK/UV/RX/XS      | Accessorio    | RX/XS                            | Ricarica; sanificazione; trasporto | 30 dispositivi; ciclo UV-C 3 minuti            |
| TKBAG            | Accessorio    | RX/XS; RX/YS                     | Trasporto                          | Fino a 60 ricevitori                           |
| CLIPV4           | Accessorio    | TX/INF                           | Audio                              | Microfono a clip                               |
| NECK-V4          | Accessorio    | TX/INF                           | Audio                              | Microfono ad archetto                          |
| USBTYC           | Accessorio    | RX/YS; TX/INF; CH/RX/XS; CH/RX/Y | Alimentazione                      | USB Type-C                                     |
| CH/USB/DUAL-BLCK | Accessorio    | Universale USB                   | Alimentazione                      | Doppia uscita                                  |
| LAN/RX/X-V1      | Accessorio    | Ricevitori Whisper               | Indossabilità                      | Silicone; 2 mm                                 |
| LAN/TX/INF       | Accessorio    | TX e RX Infinity                 | Indossabilità                      | Silicone; 10 mm                                |
| LN/RX/MN/PVC     | Accessorio    | Ricevitori Whisper               | Indossabilità                      | PVC; 10 mm                                     |

# 6 Contenuti dei prodotti principali

I testi seguenti costituiscono la base contenutistica per il wireframe e per il popolamento iniziale di WooCommerce.

Whisper X, Whisper Y e Trasmettitore Infinity appartengono allo stesso ecosistema: utilizzano il protocollo brevettato INFINITY, operano nella banda 2400-2483 MHz con selezione automatica del canale e supportano l'associazione rapida Near Field Pairing e NFC. I ricevitori X e Y possono essere usati insieme nello stesso gruppo.

## 6.1 Confronto rapido

| **Dato**       | **Whisper X**                                  | **Whisper Y**                                  | **Trasmettitore Infinity**                 |
|----------------|------------------------------------------------|------------------------------------------------|--------------------------------------------|
| Ruolo          | Ricevitore                                     | Ricevitore                                     | Trasmettitore                              |
| Utilizzo       | Direttamente sull'orecchio                     | Al collo con auricolare                        | Guida con microfono integrato o esterno    |
| Comunicazione  | Unidirezionale                                 | Unidirezionale                                 | Unidirezionale                             |
| Portata        | 100 m                                          | 100 m                                          | 100 m                                      |
| Autonomia      | 35 h                                           | 150 h                                          | 80 h                                       |
| Tempo ricarica | 1 h                                            | 4 h                                            | 1,5 h                                      |
| Ricarica       | Base magnetica                                 | USB-C                                          | USB-C                                      |
| Peso           | 26 g                                           | 57 g                                           | 158 g                                      |
| Compatibilità  | TX/INF; utilizzabile con Y nello stesso gruppo | TX/INF; utilizzabile con X nello stesso gruppo | Ricevitori X e Y anche nello stesso gruppo |

## 6.2 Ricevitore Whisper X

**SKU** RX/XS **Prezzo** € 90,00 **Categoria** Radioguide unidirezionali / Ricevitori

Ricevitore ultraleggero da indossare direttamente sull'orecchio, senza auricolari o cavi. Il protocollo INFINITY seleziona automaticamente la frequenza disponibile e offre ascolto a mani libere anche quando più gruppi operano nello stesso ambiente.

**Punti chiave**

- Auricolare integrato e utilizzo senza cavi

- Portata fino a 100 m

- Autonomia di 35 ore

- Ricarica su base magnetica

- Compatibile con il Trasmettitore Infinity e con Whisper Y nello stesso gruppo

| **Dato**          | **Valore**                     | **Dato**           | **Valore**                           |
|-------------------|--------------------------------|--------------------|--------------------------------------|
| Frequenza         | 2400-2483 MHz                  | Canali             | Commutazione automatica              |
| Modulazione       | GFSK                           | Altoparlante       | 32 ohm, 20 Hz-16 kHz                 |
| Batteria          | 3,7 V / 460 mAh                | Autonomia          | 35 ore                               |
| Portata           | 100 m                          | Comunicazione      | Unidirezionale                       |
| Alimentazione     | 5 VCC                          | Ricarica           | Base magnetica                       |
| Tempo di ricarica | 1 ora                          | Peso               | 26 g                                 |
| Garanzia          | 2 anni sui prodotti acquistati | Assistenza tecnica | Per tutta la vita utile del prodotto |

**Prodotti correlati:** Trasmettitore Infinity; base CH/RX/XS; valigia UV-C; TKBAG; laccetti ricevitore

**Slug consigliato:** ricevitore-whisper-x

## 6.3 Ricevitore Whisper Y

**SKU** RX/YS **Prezzo** € 90,00 **Categoria** Radioguide unidirezionali / Ricevitori

Ricevitore compatto da portare al collo e collegare a un auricolare con jack da 3,5 mm. È progettato per tour prolungati e giornate di utilizzo continuativo, con autonomia fino a 150 ore e ricarica USB-C.

**Punti chiave**

- Autonomia di 150 ore

- Uscita audio da 3,5 mm

- Portata fino a 100 m

- Ricarica USB-C

- Compatibile con il Trasmettitore Infinity e con Whisper X nello stesso gruppo

| **Dato**          | **Valore**                     | **Dato**           | **Valore**                           |
|-------------------|--------------------------------|--------------------|--------------------------------------|
| Frequenza         | 2400-2483 MHz                  | Canali             | Commutazione automatica              |
| Modulazione       | GFSK                           | Uscita audio       | Jack cuffie 3,5 mm                   |
| Batteria          | 3,7 V / 1980 mAh               | Autonomia          | 150 ore                              |
| Portata           | 100 m                          | Comunicazione      | Unidirezionale                       |
| Alimentazione     | USB Type-C, 5 VCC              | Ricarica           | USB-C                                |
| Tempo di ricarica | 4 ore                          | Peso               | 57 g                                 |
| Garanzia          | 2 anni sui prodotti acquistati | Assistenza tecnica | Per tutta la vita utile del prodotto |

**Prodotti correlati:** Trasmettitore Infinity; base CH/RX/Y; TKBAG; cavo USB-C; laccetti compatibili

**Slug consigliato:** ricevitore-whisper-y

## 6.4 Trasmettitore Infinity

**SKU** TX/INF **Prezzo** € 130,00 **Categoria** Radioguide unidirezionali / Trasmettitori

Trasmettitore compatto che collega la guida ai ricevitori Whisper X e Whisper Y, utilizzabili anche insieme nello stesso gruppo. Può essere usato con un microfono esterno dotato di riduzione digitale del rumore oppure con il microfono beamforming integrato.

**Punti chiave**

- Un solo trasmettitore per ricevitori X e Y

- Microfono esterno o integrato

- Portata fino a 100 m

- Autonomia di 80 ore

- Anello LED RGB e accensione o spegnimento automatico dei ricevitori associati

| **Dato**          | **Valore**                     | **Dato**              | **Valore**                           |
|-------------------|--------------------------------|-----------------------|--------------------------------------|
| Frequenza         | 2400-2483 MHz                  | Canali                | Commutazione automatica              |
| Modulazione       | GFSK                           | Dato radio dichiarato | 10 dBi / 10 mW                       |
| Microfono         | Esterno e integrato            | Batteria              | 3,7 V / 7000 mAh                     |
| Autonomia         | 80 ore                         | Portata               | 100 m                                |
| Comunicazione     | Unidirezionale                 | Alimentazione         | USB Type-C, 5 V                      |
| Tempo di ricarica | 1,5 ore                        | Peso                  | 158 g                                |
| Garanzia          | 2 anni sui prodotti acquistati | Assistenza tecnica    | Per tutta la vita utile del prodotto |

**Prodotti correlati:** Whisper X; Whisper Y; base CH/TX/X; CLIPV4; NECK-V4; cavo USB-C; laccetto TX

**Slug consigliato:** trasmettitore-infinity

# 7 Contenuti per ricarica e sanificazione

## 7.1 Base di ricarica per ricevitori Whisper X

**SKU** CH/RX/XS **Prezzo** € 350,00 **Categoria** Accessori per radioguide / Ricarica e sanificazione

Base dedicata alla ricarica simultanea di 30 ricevitori Whisper X. Ogni dispositivo si inserisce nel proprio alloggiamento e si collega tramite contatti pogo pin e accoppiamento magnetico.

**Punti chiave**

- Capacità 30 ricevitori

- Inserimento magnetico senza cavi individuali

- Alimentazione USB-C Power Delivery

| **Dato**   | **Valore**              | **Dato**   | **Valore**                         |
|------------|-------------------------|------------|------------------------------------|
| Input      | 20 VCC, USB Type-C PD   | Corrente   | 5 A                                |
| Potenza    | 100 W                   | Protocollo | PD 2.0 / PD 3.0 / PPS              |
| Capacità   | 30 ricevitori Whisper X | Contatti   | Pogo pin e accoppiamento magnetico |
| Dimensioni | 270 x 180 x 25 mm       | Peso       | 800 g                              |

**Prodotti correlati:** Ricevitore Whisper X; cavo USB-C; adattatore USB doppio

**Slug consigliato:** base-ricarica-whisper-x

## 7.2 Base di ricarica per ricevitori Whisper Y

**SKU** CH/RX/Y **Prezzo** € 350,00 **Categoria** Accessori per radioguide / Ricarica e sanificazione

Base dedicata alla ricarica simultanea di 30 ricevitori Whisper Y. I dispositivi si collegano direttamente tramite USB-C, mentre la base utilizza alimentazione USB-C Power Delivery.

**Punti chiave**

- Capacità 30 ricevitori

- Connessioni USB-C dedicate

- Gestione centralizzata della ricarica

| **Dato**   | **Valore**              | **Dato**    | **Valore**            |
|------------|-------------------------|-------------|-----------------------|
| Input      | 20 VCC, USB Type-C PD   | Corrente    | 5 A                   |
| Potenza    | 100 W                   | Protocollo  | PD 2.0 / PD 3.0 / PPS |
| Capacità   | 30 ricevitori Whisper Y | Connessione | USB Type-C maschio    |
| Dimensioni | 325 x 175 x 30 mm       | Peso        | 980 g                 |

**Prodotti correlati:** Ricevitore Whisper Y; cavo USB-C; adattatore USB doppio

**Slug consigliato:** base-ricarica-whisper-y

## 7.3 Base di ricarica TX

**SKU** CH/TX/X **Prezzo** € 260,00 **Categoria** Accessori per radioguide / Ricarica e sanificazione

Base dedicata alla ricarica simultanea di 20 trasmettitori Infinity. Ogni dispositivo si collega tramite USB-C; la stazione è alimentata mediante connessione IEC.

**Punti chiave**

- Capacità 20 trasmettitori

- Connessioni USB-C per i dispositivi

- Alimentazione 110 o 220 V

| **Dato**   | **Valore**                    | **Dato**    | **Valore**         |
|------------|-------------------------------|-------------|--------------------|
| Input      | 110 / 220 VCA, connettore IEC | Corrente    | 1,45 A             |
| Frequenza  | 50 / 60 Hz                    | Potenza     | 320 W              |
| Capacità   | 20 trasmettitori Infinity     | Connessione | USB Type-C maschio |
| Dimensioni | 375 x 230 x 73 mm             | Peso        | 2300 g             |

**Prodotti correlati:** Trasmettitore Infinity

**Slug consigliato:** base-ricarica-trasmettitore-infinity

## 7.4 Valigia di ricarica e sanificazione UV-C Whisper X

**SKU** TK/UV/RX/XS **Prezzo** € 490,00 **Categoria** Accessori per radioguide / Ricarica e sanificazione

Valigia rigida che combina trasporto, ricarica e sanificazione UV-C per 30 ricevitori Whisper X. Il ciclo di sanificazione dura 3 minuti e può essere eseguito senza interrompere la ricarica.

**Punti chiave**

- Capacità 30 ricevitori Whisper X

- Le funzioni di ricarica e sanificazione UV-C operano in modo indipendente

- Ciclo di sanificazione di 3 minuti

- Struttura rigida per il trasporto

| **Dato**             | **Valore**              | **Dato**           | **Valore**                    |
|----------------------|-------------------------|--------------------|-------------------------------|
| Capacità             | 30 ricevitori Whisper X | Funzioni           | Ricarica e sanificazione UV-C |
| Ciclo UV-C           | 3 minuti                | Struttura          | Valigia rigida da trasporto   |
| Dimensioni da chiusa | 336 x 300 x 148 mm      | Ingombro da aperta | 350 mm                        |

**Prodotti correlati:** Ricevitore Whisper X

**Slug consigliato:** valigia-ricarica-sanificazione-whisper-x

# 8 Contenuti per trasporto microfoni e alimentazione

## 8.1 Borsa da trasporto Travel Kit

**SKU** TKBAG **Prezzo** € 35,00 **Categoria** Accessori per radioguide / Borse e trasporto

Borsa in nylon per organizzare e trasportare fino a 60 ricevitori Whisper tra tour, sedi ed eventi.

**Punti chiave**

- Capacità fino a 60 ricevitori

- Struttura in nylon

- Formato compatto per il trasporto

| **Dato**  | **Valore**           | **Dato**   | **Valore**              |
|-----------|----------------------|------------|-------------------------|
| Materiale | Nylon                | Dimensioni | 34 x 23 x 12 cm (8 + 4) |
| Capacità  | Fino a 60 ricevitori |            |                         |

**Prodotti correlati:** Ricevitore Whisper X; Ricevitore Whisper Y

**Slug consigliato:** borsa-trasporto-travel-kit

## 8.2 Microfono Light Plus Clip

**SKU** CLIPV4 **Prezzo** € 15,00 **Categoria** Accessori per radioguide / Microfoni

Microfono esterno a clip da utilizzare con il Trasmettitore Infinity per parlare al gruppo mantenendo libere le mani.

**Punti chiave**

- Formato a clip

- Accessorio per il Trasmettitore Infinity

- Alternativa al microfono integrato

| **Dato**  | **Valore**       | **Dato**      | **Valore**             |
|-----------|------------------|---------------|------------------------|
| Tipologia | Microfono a clip | Compatibilità | Trasmettitore Infinity |

**Prodotti correlati:** Trasmettitore Infinity; Ricevitore Whisper X; Ricevitore Whisper Y

**Slug consigliato:** microfono-light-plus-clip

## 8.3 Microfono ad archetto

**SKU** NECK-V4 **Prezzo** € 29,00 **Categoria** Accessori per radioguide / Microfoni

Microfono ad archetto per il Trasmettitore Infinity, pensato per mantenere stabile la posizione del microfono durante la conduzione del gruppo.

**Punti chiave**

- Utilizzo a mani libere

- Posizionamento stabile

- Compatibile con il Trasmettitore Infinity

| **Dato**  | **Valore**            | **Dato**      | **Valore**             |
|-----------|-----------------------|---------------|------------------------|
| Tipologia | Microfono ad archetto | Compatibilità | Trasmettitore Infinity |

**Prodotti correlati:** Trasmettitore Infinity; Ricevitore Whisper X; Ricevitore Whisper Y

**Slug consigliato:** microfono-archetto-whisper

## 8.4 Cavo USB Type-C

**SKU** USBTYC **Prezzo** € 5,00 **Categoria** Accessori per radioguide / Alimentazione e cavi

Cavo USB Type-C per la ricarica e l'alimentazione dei dispositivi e delle basi Whisper compatibili.

**Punti chiave**

- Connessione USB Type-C

- Accessorio di alimentazione

- Utilizzabile con i prodotti USB-C compatibili

| **Dato**    | **Valore** | **Dato**      | **Valore**                           |
|-------------|------------|---------------|--------------------------------------|
| Connessione | USB Type-C | Compatibilità | Whisper Y; TX/INF; CH/RX/XS; CH/RX/Y |

**Prodotti correlati:** Adattatore USB doppio; prodotti Whisper con USB-C

**Slug consigliato:** cavo-usb-type-c-whisper

## 8.5 Adattatore USB doppio nero con logo Whisper

**SKU** CH/USB/DUAL-BLCK **Prezzo** € 6,00 **Categoria** Accessori per radioguide / Alimentazione e cavi

Adattatore USB doppio per alimentare due connessioni di ricarica compatibili, con finitura nera e logo Whisper.

**Punti chiave**

- Due uscite USB

- Accessorio per la ricarica

- Finitura nera con logo Whisper

| **Dato**  | **Valore**            | **Dato** | **Valore** |
|-----------|-----------------------|----------|------------|
| Tipologia | Adattatore USB doppio | Colore   | Nero       |
| Logo      | Whisper               |          |            |

**Prodotti correlati:** Cavo USB Type-C; prodotti Whisper alimentati via USB

**Slug consigliato:** adattatore-usb-doppio-whisper

# 9 Contenuti per i laccetti

## 9.1 Laccetto tubolare per ricevitori

**SKU** LAN/RX/X-V1 **Prezzo** € 1,50 **Categoria** Accessori per radioguide / Laccetti

Laccetto tubolare in silicone per ricevitori Whisper, leggero e adatto all'utilizzo quotidiano.

**Punti chiave**

- Silicone nero

- Diametro 2 mm

- Lunghezza 440 mm

- Peso 4,15 g

| **Dato**                 | **Valore**     | **Dato**             | **Valore**     |
|--------------------------|----------------|----------------------|----------------|
| Materiale                | Silicone       | Colore               | Nero           |
| Diametro                 | 2 mm           | Lunghezza            | 440 mm         |
| Anello terminale         | 50 mm          | Peso                 | 4,15 g         |
| Resistenza all'acqua     | Uso quotidiano | Resistenza al sudore | Uso quotidiano |
| Temperatura di esercizio | 0 °C / +50 °C  | Finitura             | Opaca          |

**Prodotti correlati:** Ricevitori Whisper compatibili

**Slug consigliato:** laccetto-tubolare-ricevitori-whisper

## 9.2 Laccetto in silicone nero per TX e RX Infinity

**SKU** LAN/TX/INF **Prezzo** € 1,80 **Categoria** Accessori per radioguide / Laccetti

Laccetto piatto in silicone nero con logo stampato per dispositivi TX e RX dell'ecosistema Infinity.

**Punti chiave**

- Silicone nero

- Larghezza 10 mm

- Lunghezza 440 mm

- Logo stampato

| **Dato**             | **Valore**     | **Dato**                 | **Valore**     |
|----------------------|----------------|--------------------------|----------------|
| Materiale            | Silicone       | Colore                   | Nero           |
| Larghezza            | 10 mm          | Lunghezza                | 440 mm         |
| Anello terminale     | 70 mm          | Peso                     | 17 g           |
| Logo                 | Stampato       | Resistenza all'acqua     | Uso quotidiano |
| Resistenza al sudore | Uso quotidiano | Temperatura di esercizio | 0 °C / +50 °C  |
| Finitura             | Opaca          |                          |                |

**Prodotti correlati:** Trasmettitore Infinity; ricevitori Infinity compatibili

**Slug consigliato:** laccetto-silicone-infinity

## 9.3 Laccetto in PVC con logo Whisper

**SKU** LN/RX/MN/PVC **Prezzo** € 1,50 **Categoria** Accessori per radioguide / Laccetti

Laccetto piatto in PVC nero con logo Whisper rosso stampato, destinato ai ricevitori compatibili.

**Punti chiave**

- PVC nero

- Larghezza 10 mm

- Lunghezza 440 mm

- Logo Whisper rosso

| **Dato**             | **Valore**     | **Dato**                 | **Valore**     |
|----------------------|----------------|--------------------------|----------------|
| Materiale            | PVC            | Colore                   | Nero           |
| Larghezza            | 10 mm          | Lunghezza                | 440 mm         |
| Anello terminale     | 50 mm          | Peso                     | 12 g           |
| Logo                 | Rosso stampato | Resistenza all'acqua     | Uso quotidiano |
| Resistenza al sudore | Uso quotidiano | Temperatura di esercizio | 0 °C / +50 °C  |
| Finitura             | Opaca          |                          |                |

**Prodotti correlati:** Ricevitori Whisper compatibili

**Slug consigliato:** laccetto-pvc-logo-whisper

Indicazione di conservazione comune: conservare in luogo fresco e asciutto ed evitare l'esposizione prolungata alla luce solare diretta e alle alte temperature.
