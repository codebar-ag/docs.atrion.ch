---
description: "atrion API document_unlink (POST /documents/{id}/unlink): Rimuove collegamenti di un documento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_unlink

`POST /api/atrion/v1/documents/{id}/unlink`

Rimuove collegamenti di un documento. Mantiene almeno un record, e uno del suo mandato; il documento stesso resta.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_unlink` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.unlink` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `links` | Elenco di object | sì | Record a cui il documento non appartiene più. |
