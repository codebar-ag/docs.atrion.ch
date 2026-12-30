---
description: "atrion API quality_check_update (PATCH /quality_checks/{id}): Modifica campi del controllo dei dati."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_update

`PATCH /api/atrion/v1/quality_checks/{id}`

Modifica campi del controllo dei dati. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `quality_check_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `quality_check.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `batch_size` | integer |  | Record controllati prima che i risultati vengano salvati, da 1 a 1000; per i controlli che interrogano un registro online. |
| `enabled` | boolean |  | True: funziona in background secondo il suo intervallo. |
| `interval` | string: `daily`, `weekly`, `monthly` |  | Intervallo |
| `name` | string |  | Nome |
| `purpose` | string |  | Che cosa cerca il controllo. |
