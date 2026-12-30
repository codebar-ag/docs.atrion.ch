---
description: "atrion API kai_restore (POST /op/kai.restore): Riprende una conversazione con Kai dall'archivio."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_restore

`POST /api/atrion/v1/op/kai.restore`

Riprende una conversazione con Kai dall'archivio.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_restore` |
| Diritto | atrion_kai.group_kai |
| Tipo | scrittura |
| Operazione | `kai.restore` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | uuid | sì | Id della conversazione. |
