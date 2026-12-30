---
description: "atrion API record_tasks (POST /op/record.tasks): Compiti aperti e promemoria di atrion con la loro scadenza: con resource e id quelli di un record, senza di …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_tasks

`POST /api/atrion/v1/op/record.tasks`

Compiti aperti e promemoria di atrion con la loro scadenza: con resource e id quelli di un record, senza di essi i compiti della persona che chiede. Le scadenze dei contratti sono in lease.deadlines.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `record_tasks` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `record.tasks` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_to` | date |  | Solo i compiti in scadenza in questo giorno o prima. |
| `id` | uuid |  | Id del record. |
| `limit` | integer |  | Numero massimo di compiti, i più urgenti per primi. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` |  | Solo i compiti di un record: che cosa è, insieme a id. |
