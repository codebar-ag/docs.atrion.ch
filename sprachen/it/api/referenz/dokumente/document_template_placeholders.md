---
description: "atrion API document_template_placeholders (POST /op/document_template.placeholders): Elenca i segnaposto che un modello per un tipo di record può usare."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_placeholders

`POST /api/atrion/v1/op/document_template.placeholders`

Elenca i segnaposto che un modello per un tipo di record può usare.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_template_placeholders` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document_template.placeholders` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` | sì | Tipo di record per cui vale il modello. |
