---
description: "atrion API mandate_reactivate (POST /mandates/{id}/reactivate): Takes back a termination, or brings an archived mandate back to active."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_reactivate

`POST /api/atrion/v1/mandates/{id}/reactivate`

Takes back a termination, or brings an archived mandate back to active. The properties that ended with it (end_properties) come back too, with the leases handed over. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `mandate_reactivate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `mandate.reactivate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
