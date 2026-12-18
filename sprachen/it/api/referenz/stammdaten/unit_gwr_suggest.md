---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Proposes the EWID of the units of a building that have a type with EWID and none yet: the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. A pair that is the only best for both with a score of at least 0.9 is taken with apply (and the empty dwelling numbers with it); the others wait on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_gwr_suggest` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `unit.gwr_suggest` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `apply` | boolean |  | Take every EWID that matches clearly. |
