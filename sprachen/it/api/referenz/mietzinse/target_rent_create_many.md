---
description: "atrion API target_rent_create_many (POST /op/target_rent.create_many): Crea fino a 500 pigioni teoriche in una volta, tutte o nessuna, per es. quelle di un …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create_many

`POST /api/atrion/v1/op/target_rent.create_many`

Crea fino a 500 pigioni teoriche in una volta, tutte o nessuna, per es. quelle di un immobile o di una ripresa da un altro sistema. Ogni errore indica l'oggetto e il campo, per es. rents[3].components[0].amount; dry_run verifica soltanto e restituisce tutti gli errori. Da Rimo: nettoneu è la componente net, nkneu advance_ancillary; con onlybtoneu, btoneu è net.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `target_rent_create_many` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `target_rent.create_many` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `rents` | Elenco di object | sì | Fino a 500 pigioni teoriche, ognuna come per target_rent.create. |
