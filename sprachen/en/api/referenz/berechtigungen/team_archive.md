---
description: "atrion API team_archive (POST /teams/{id}/archive): Archives a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_archive

`POST /api/atrion/v1/teams/{id}/archive`

Archives a team. It stays stored and can be restored; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `team_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `team.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
