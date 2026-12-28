---
description: "atrion API document_enclosure_update (PATCH /document_enclosures/{id}): Modifica campi dell'allegato."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_update

`PATCH /api/atrion/v1/document_enclosures/{id}`

Modifica campi dell'allegato. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_enclosure_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document_enclosure.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `content` | string |  | Il PDF in base64, senza protezione con password. L'amministrazione ha il diritto di usarlo; atrion non fornisce testi di terzi. |
| `edition` | string |  | Edizione come indicata nel documento, per es. 2026. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Solo per i testi in questa lingua; null: per tutti. |
| `name` | string |  | Titolo come indicato nel documento, per es. Allgemeine Bedingungen. |
