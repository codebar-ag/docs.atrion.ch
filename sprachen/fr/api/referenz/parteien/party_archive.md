---
description: "atrion API party_archive (POST /parties/{id}/archive): Archives a party."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_archive

`POST /api/atrion/v1/parties/{id}/archive`

Archives a party. It stays stored and can be restored; nothing is deleted.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `party.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
