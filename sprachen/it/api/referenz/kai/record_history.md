---
description: "atrion API record_history (POST /op/record.history): Che cosa è cambiato in un record e quando: ogni campo con il valore prima e dopo, ed eventi come …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_history

`POST /api/atrion/v1/op/record.history`

Che cosa è cambiato in un record e quando: ogni campo con il valore prima e dopo, ed eventi come un'attivazione. Solo i campi che la persona può leggere, e mai chi li ha modificati. Ciò che vale oggi si legge nel record stesso.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `record_history` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `record.history` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | uuid | sì | Id del record. |
| `limit` | integer |  | Numero massimo di voci, le più recenti per prime. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` | sì | Che cosa è il record. |
