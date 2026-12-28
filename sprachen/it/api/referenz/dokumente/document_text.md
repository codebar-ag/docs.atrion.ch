---
description: "atrion API document_text (POST /documents/{id}/text): Legge il testo di un documento, per es. di un PDF, in parti di 8000 caratteri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_text

`POST /api/atrion/v1/documents/{id}/text`

Legge il testo di un documento, per es. di un PDF, in parti di 8000 caratteri. document.search trova il documento, anche tramite parole del suo testo.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_text` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document.text` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `offset` | integer |  | Da dove continuare: next_offset della risposta precedente. |
