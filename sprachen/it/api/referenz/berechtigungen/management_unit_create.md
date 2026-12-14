---
description: "atrion API management_unit_create (POST /management_units): Creates a management unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_create

`POST /api/atrion/v1/management_units`

Creates a management unit. With dry_run it only checks and returns all errors.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `management_unit_create` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `management_unit.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string | sì | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `name` | string | sì | Name |
| `sequence` | integer |  | Sequence |
| `address_contact` | Valore: id o codice |  | Address and sender of letters from this unit. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |
| `users` | Elenco di Valore: id o codice |  | atrion Users who see the mandates of this management unit. |
| `teams` | Elenco di Valore: id o codice |  | The teams that work for this management unit. |
