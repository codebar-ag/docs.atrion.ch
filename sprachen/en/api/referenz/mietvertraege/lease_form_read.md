---
description: "atrion API lease_form_read (GET /lease_forms/{id}): Reads one cantonal form for the initial rent by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_read

`GET /api/atrion/v1/lease_forms/{id}`

Reads one cantonal form for the initial rent by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `lease_form_read` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_form.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
