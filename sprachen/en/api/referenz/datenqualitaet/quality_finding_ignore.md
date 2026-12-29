---
description: "atrion API quality_finding_ignore (POST /quality_findings/{id}/ignore): Dismisses an active finding: it stays out of the open list as long as a run finds it …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_ignore

`POST /api/atrion/v1/quality_findings/{id}/ignore`

Dismisses an active finding: it stays out of the open list as long as a run finds it with the same facts. With others it is active again, and done once it is corrected. For a proposal from the GWR, the id stays missing until the building or unit is looked up again.

| Property | Value |
|---|---|
| MCP tool | `quality_finding_ignore` |
| Right | atrion User |
| Type | writing |
| Operation | `quality_finding.ignore` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
