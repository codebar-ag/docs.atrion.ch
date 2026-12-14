---
description: "atrion API membership_create (POST /memberships): Creates a membership."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_create

`POST /api/atrion/v1/memberships`

Creates a membership. With dry_run it only checks and returns all errors.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `membership.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | requête |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `party` | Valeur : id ou code | oui | Party |
| `contact` | Valeur : id ou code | oui | Member |
| `role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `member`) |  | Role: id or code of atrion.master.membership.role; default member. |
| `share` | number |  | Fraction between 0 and 1, for example a co-ownership quota. |
| `date_start` | date |  | Member from |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_date` | date-time |  | Imported on |
