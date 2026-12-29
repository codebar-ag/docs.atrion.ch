---
description: "atrion API privacy_request_refuse (POST /privacy_requests/{id}/refuse): Refuses an open request with a reason, for example without proof of the identity."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_refuse

`POST /api/atrion/v1/privacy_requests/{id}/refuse`

Refuses an open request with a reason, for example without proof of the identity. The person must be told the reason (art. 26 FADP).

| Property | Value |
|---|---|
| MCP tool | `privacy_request_refuse` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `privacy_request.refuse` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `reason` | string | yes | Why the request is refused. |
