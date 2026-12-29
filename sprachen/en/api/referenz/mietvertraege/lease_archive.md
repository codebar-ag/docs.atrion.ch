---
description: "atrion API lease_archive (POST /leases/{id}/archive): Archives a lease."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_archive

`POST /api/atrion/v1/leases/{id}/archive`

Archives a lease. It stays stored, nothing is deleted, but it cannot be restored.

| Property | Value |
|---|---|
| MCP tool | `lease_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `lease.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
