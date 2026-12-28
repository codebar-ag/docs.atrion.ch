---
description: "atrion API kai_sources (POST /op/kai.sources): Elenca le fonti del sapere di Kai con tipo, tema e data, le più recenti per prime, e quante ce ne sono per …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Elenca le fonti del sapere di Kai con tipo, tema e data, le più recenti per prime, e quante ce ne sono per tipo e tema.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_sources` |
| Diritto | atrion_kai.group_kai |
| Tipo | lettura |
| Operazione | `kai.sources` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `kind` | string |  | Solo fonti di questo tipo: il suo codice da kinds. |
| `limit` | integer |  | Numero massimo di fonti. |
| `offset` | integer |  | Numero di fonti da saltare. |
| `text` | string |  | Parole del titolo, del tema o dell'autore. |
| `topic` | string |  | Solo fonti di questo tema: il suo codice da topics. |
