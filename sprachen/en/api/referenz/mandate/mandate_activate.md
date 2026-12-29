---
description: "atrion API mandate_activate (POST /mandates/{id}/activate): Activates a mandate in draft after checking its basic data (name, address, start)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Activates a mandate in draft after checking its basic data (name, address, start). Returns all missing data at once. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `mandate_activate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `mandate.activate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
