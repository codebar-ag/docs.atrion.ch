---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Changes the vacancy of a unit from a day: the vacancy of that day ends the day before …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. Only vacancies; «let» comes from a lease, never by hand.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `occupancy_split_vacancy` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `occupancy.split_vacancy` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `available_from` | date |  | From when the unit can be let. |
| `date_start` | date | sì | First day of the new vacancy; may lie in the future. |
| `note` | string |  | Note on the new vacancy. |
| `planned_end` | date |  | The new vacancy is planned until then, e.g. renovation until 30 June. |
| `vacancy_reason` | Valore: id o codice (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | sì | Reason of the new vacancy: id or code, e.g. renovation. |
