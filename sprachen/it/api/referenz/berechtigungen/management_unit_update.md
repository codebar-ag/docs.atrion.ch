---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Changes fields of a management unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Changes fields of a management unit. Fields left out stay as they are.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `management_unit_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `management_unit.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string |  | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `address_contact` | Valore: id o codice |  | Address and sender of letters from this unit. |
| `users` | Elenco di Valore: id o codice |  | atrion Users who see the mandates of this management unit. |
| `teams` | Elenco di Valore: id o codice |  | The teams that work for this management unit. |
