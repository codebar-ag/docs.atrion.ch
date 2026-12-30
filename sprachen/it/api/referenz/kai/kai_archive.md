---
description: "atrion API kai_archive (POST /op/kai.archive): Archivia una conversazione con Kai, con o senza riscontro della persona."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_archive

`POST /api/atrion/v1/op/kai.archive`

Archivia una conversazione con Kai, con o senza riscontro della persona. Gli atrion Administrator leggono il riscontro nell'audit.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_archive` |
| Diritto | atrion_kai.group_kai |
| Tipo | scrittura |
| Operazione | `kai.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `feedback` | string: `good`, `bad` |  | Se la conversazione è stata utile. Solo ciò che ha detto la persona, mai la propria opinione. |
| `feedback_text` | string |  | Che cosa era giusto o sbagliato, con le parole della persona; solo con feedback. |
| `id` | uuid | sì | Id della conversazione. |
