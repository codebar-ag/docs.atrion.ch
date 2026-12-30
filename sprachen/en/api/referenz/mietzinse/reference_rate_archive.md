---
description: "atrion API reference_rate_archive (POST /reference_rates/{id}/archive): Archives a mortgage reference interest rate."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# reference_rate_archive

`POST /api/atrion/v1/reference_rates/{id}/archive`

Archives a mortgage reference interest rate. It stays stored and can be restored in atrion; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `reference_rate_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `reference_rate.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
