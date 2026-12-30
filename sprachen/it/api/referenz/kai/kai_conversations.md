---
description: "atrion API kai_conversations (POST /op/kai.conversations): Elenca le conversazioni con Kai della persona che chiede, mai quelle di altri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversations

`POST /api/atrion/v1/op/kai.conversations`

Elenca le conversazioni con Kai della persona che chiede, mai quelle di altri.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_conversations` |
| Diritto | atrion_kai.group_kai |
| Tipo | lettura |
| Operazione | `kai.conversations` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `archived` | boolean |  | True: invece quelle archiviate. |
| `limit` | integer |  | Numero massimo di conversazioni. |
| `offset` | integer |  | Conversazioni da saltare. |
| `text` | string |  | Parole del titolo o di una domanda. |
