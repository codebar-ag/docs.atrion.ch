---
description: "atrion API price_index_update (PATCH /price_indexes/{id}): Modifica campi dell'indice dei prezzi al consumo."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_update

`PATCH /api/atrion/v1/price_indexes/{id}`

Modifica campi dell'indice dei prezzi al consumo. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `price_index_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `price_index.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `base_month` | date |  | Base dell'indice: il mese il cui indice è 100. Si possono confrontare solo valori sulla stessa base. |
| `month` | date |  | Primo giorno del mese. |
| `published_on` | date |  | Null: si considera pubblicato dal secondo mese dopo il mese. |
| `value` | number |  | Indice totale dell'Ufficio federale di statistica (UST). Un valore modificato qui resta, qualunque cosa porti un aggiornamento. |
