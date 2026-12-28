---
description: "atrion API quality_finding_apply (POST /quality_findings/{id}/apply): Takes the proposal of a finding whose next_step is apply, through the operation a user …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_apply

`POST /api/atrion/v1/quality_findings/{id}/apply`

Takes the proposal of a finding whose next_step is apply, through the operation a user would run (e.g. contact.update), and closes the finding. A finding that needs a choice or work by hand is refused.

| Property | Value |
|---|---|
| MCP tool | `quality_finding_apply` |
| Right | atrion User |
| Type | writing |
| Operation | `quality_finding.apply` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
