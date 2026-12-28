---
description: "atrion API setting_reset (POST /settings/{id}/reset): Ripristina il valore predefinito di un'impostazione o, con mandate, rimuove il valore proprio di quel …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_reset

`POST /api/atrion/v1/settings/{id}/reset`

Ripristina il valore predefinito di un'impostazione o, con mandate, rimuove il valore proprio di quel mandato. Solo atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `setting_reset` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `setting.reset` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `mandate` | uuid |  | Rimuove il valore proprio di questo mandato; vale di nuovo il valore dell'istanza. |
