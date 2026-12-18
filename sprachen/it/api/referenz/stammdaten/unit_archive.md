---
description: "atrion API unit_archive (POST /units/{id}/archive): Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. Nothing is deleted. Only atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `unit.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date` | date |  | First day the unit no longer exists, today or earlier; default today. Its occupancy ends the day before. |
| `reason` | string | sì | Why, e.g. merged with 12/102. |
