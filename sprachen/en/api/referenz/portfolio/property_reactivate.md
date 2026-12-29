---
description: "atrion API property_reactivate (POST /properties/{id}/reactivate): Takes back the end of a property that is not archived, also one that lies ahead: it is in …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_reactivate

`POST /api/atrion/v1/properties/{id}/reactivate`

Takes back the end of a property that is not archived, also one that lies ahead: it is in draft or active as before, with its ownership, occupancy and target rents, and the leases handed over run on as they were. Its mandate has to be active. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `property_reactivate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `property.reactivate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
