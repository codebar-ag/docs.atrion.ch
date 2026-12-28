---
description: "atrion API rent_index_lookup (POST /op/rent_index.lookup): Le due cifre su cui si basa una pigione in Svizzera, per un giorno: il tasso di riferimento in …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_index_lookup

`POST /api/atrion/v1/op/rent_index.lookup`

Le due cifre su cui si basa una pigione in Svizzera, per un giorno: il tasso di riferimento in vigore e l'ultimo indice dei prezzi al consumo pubblicato. Non modifica nulla.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `rent_index_lookup` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `rent_index.lookup` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `base_month` | date |  | Base dell'indice dei prezzi, per confrontarlo con un valore precedente su quella base; senza indicazione, la base su cui l'UST pubblicava allora. |
| `date` | date | sì | Il giorno da consultare. |
