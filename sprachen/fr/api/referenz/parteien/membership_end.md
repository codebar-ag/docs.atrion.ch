---
description: "atrion API membership_end (POST /memberships/{id}/end): Ends a membership on a date with a reason."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Ends a membership on a date with a reason. The membership stays in the history.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `membership.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Last day of the membership. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) | oui | Why it ends: id or code of atrion.master.membership.end.reason. |
