---
description: "atrion API gwr_missing (POST /op/gwr.missing): The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. Take a proposal with gwr.take, drop it with gwr.dismiss.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `gwr_missing` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `gwr.missing` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `kind` | string: `egid`, `ewid` |  | Only buildings (egid) or only units (ewid). |
| `limit` | integer |  | At most this many entries. |
| `mandate` | uuid |  | Only this mandate: its id. |
| `offset` | integer |  | Skip this many entries. |
