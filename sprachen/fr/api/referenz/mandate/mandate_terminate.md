---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Terminates an active mandate: it stays active until date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Terminates an active mandate: it stays active until date_end. Only atrion Administrator and the import.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_terminate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `mandate.terminate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `termination_date` | date | oui | Day the termination was given. |
| `date_end` | date | oui | Last day of the management. |
| `termination_reason` | Valeur : id ou code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | oui | Why the mandate ends: id or code; unknown for imported legacy data. |
