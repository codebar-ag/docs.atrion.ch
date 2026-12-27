---
description: "atrion API privacy_request_read (GET /privacy_requests/{id}): Reads one privacy request by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_read

`GET /api/atrion/v1/privacy_requests/{id}`

Reads one privacy request by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_read` |
| Right | atrion_privacy.group_person_export |
| Type | reading |
| Operation | `privacy_request.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
