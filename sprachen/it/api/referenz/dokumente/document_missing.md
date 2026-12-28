---
description: "atrion API document_missing (POST /op/document.missing): Elenca i documenti che i record devono avere (document_target) e che mancano, sono scaduti, scadono …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_missing

`POST /api/atrion/v1/op/document.missing`

Elenca i documenti che i record devono avere (document_target) e che mancano, sono scaduti, scadono presto o sono stati richiesti.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_missing` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document.missing` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `cursor` | string |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `limit` | integer |  | Voci per pagina, al massimo 200. |
| `mandate` | uuid |  | Solo questo mandato, con tutti i suoi record. |
| `record` | object |  | Solo questo record: un mandato, un immobile o un oggetto. |
| `record.id` | uuid | sì | Id del record. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | sì | Tipo di record. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Solo questo stato. |
