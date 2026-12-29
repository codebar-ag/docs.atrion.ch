---
description: "atrion API property_request_activation (POST /properties/{id}/request_activation): Asks the administrators responsible for its teams, otherwise every one, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_request_activation

`POST /api/atrion/v1/properties/{id}/request_activation`

Asks the administrators responsible for its teams, otherwise every one, to check and activate a property in draft: a to-do for each. One request per person at a time.

| Property | Value |
|---|---|
| MCP tool | `property_request_activation` |
| Right | atrion User |
| Type | writing |
| Operation | `property.request_activation` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
