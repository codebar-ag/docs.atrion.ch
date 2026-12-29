---
description: "atrion API property_activate (POST /properties/{id}/activate): Activates a property in draft: its mandate is active and its address complete."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_activate

`POST /api/atrion/v1/properties/{id}/activate`

Activates a property in draft: its mandate is active and its address complete. Returns all missing data at once. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `property_activate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `property.activate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
