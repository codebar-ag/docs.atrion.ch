---
description: "atrion API kai_search (POST /op/kai.search): Trova passaggi sulla gestione immobiliare svizzera nel sapere di Kai: leggi, sentenze, autorità, manuali e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_search

`POST /api/atrion/v1/op/kai.search`

Trova passaggi sulla gestione immobiliare svizzera nel sapere di Kai: leggi, sentenze, autorità, manuali e articoli su locazione, proprietà per piani, amministrazione, costruzione e valutazione. Ogni passaggio ha una breve citazione e la sua fonte: per tutto ciò che se ne riprende vanno indicati l'ufficio o l'autore, il titolo e la data, con il link. standing dice se vale ancora.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_search` |
| Diritto | atrion_kai.group_kai |
| Tipo | lettura |
| Operazione | `kai.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Escludere le regole di tutti gli altri cantoni; se omesso, ogni passaggio indica il proprio. |
| `history` | boolean |  | Anche ciò che valeva prima, per una domanda sul passato o su una modifica; la regola di oggi è inclusa. Se omesso, decidono le parole del testo. |
| `limit` | integer |  | Numero massimo di passaggi. |
| `text` | string | sì | Domanda o parole, in qualsiasi lingua. I termini tedeschi della legge e l'articolo trovano di più: «Mietzinsherabsetzung Mangel OR 259d». |
