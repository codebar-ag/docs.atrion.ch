---
description: "atrion API setting_update (PATCH /settings/{id}): Modifica i campi di un'impostazione."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_update

`PATCH /api/atrion/v1/settings/{id}`

Modifica i campi di un'impostazione. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `setting_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `setting.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `mandate` | uuid |  | Imposta il valore proprio di questo mandato invece del valore dell'istanza. |
| `value` | oggetto | sì | Il nuovo valore: true o false, un numero o un testo, secondo il tipo dell'impostazione. Un testo vuoto non è un valore: vale il predefinito. |
