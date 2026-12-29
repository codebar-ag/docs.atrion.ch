---
description: "atrion API gwr_search (POST /op/gwr.search): Cerca nel Registro federale degli edifici e delle abitazioni (REA) per EGID o per via, numero civico e NPA, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_search

`POST /api/atrion/v1/op/gwr.search`

Cerca nel Registro federale degli edifici e delle abitazioni (REA) per EGID o per via, numero civico e NPA, anche per un edificio che atrion non ha ancora; non modifica nulla. Per un edificio di atrion usare building.gwr_lookup e unit.gwr_suggest.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `gwr.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `egid` | integer |  | EGID; l'indirizzo in tal caso non viene considerato. |
| `house_number` | string |  | Numero civico. |
| `street` | string |  | Via senza il numero civico. |
| `zip` | string |  | NPA. |
