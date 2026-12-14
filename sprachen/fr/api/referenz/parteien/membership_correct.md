---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corrects dates, share or role of a membership afterwards, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrects dates, share or role of a membership afterwards, with a required note. Only atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_correct` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `membership.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_start` | date |  | Corrected start. |
| `date_end` | date ou null |  | Corrected end; null makes it current again. |
| `share` | number ou null |  | Corrected share. |
| `role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `member`) |  | Corrected role: id or code of atrion.master.membership.role. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) ou null |  | Corrected end reason. |
| `correction_note` | string | oui | Why the data is corrected. |
