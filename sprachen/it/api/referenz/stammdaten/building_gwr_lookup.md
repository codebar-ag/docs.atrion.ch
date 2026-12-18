---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. With apply, one building found (or the egid chosen) gives EGID, year built and floors; otherwise the result waits on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `building_gwr_lookup` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `building.gwr_lookup` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `apply` | boolean |  | Take EGID, year built and floors when exactly one building is found or egid is given. |
| `egid` | integer |  | Look up this EGID instead of the building's own EGID or address, e.g. one of several found. |
