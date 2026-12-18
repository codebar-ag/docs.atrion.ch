---
description: "atrion API gwr_take (POST /op/gwr.take): Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. Without choice the best candidate is taken.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_take` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `gwr.take` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `choice` | integer |  | The EGID or EWID to take among the candidates; default the best one. |
| `proposal` | uuid | sì | Id of the proposal, from gwr.missing. |
