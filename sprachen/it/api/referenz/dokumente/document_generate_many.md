---
description: "atrion API document_generate_many (POST /op/document.generate_many): Genera fino a 20 documenti in una volta, tutti o nessuno, per es. il contratto di un …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate_many

`POST /api/atrion/v1/op/document.generate_many`

Genera fino a 20 documenti in una volta, tutti o nessuno, per es. il contratto di un appartamento e quello del suo posteggio. Ogni record riceve un proprio documento, come con document.generate.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_generate_many` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `document.generate_many` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `documents` | Elenco di object | sì | I documenti, ciascuno con il suo modello e il suo record. |
