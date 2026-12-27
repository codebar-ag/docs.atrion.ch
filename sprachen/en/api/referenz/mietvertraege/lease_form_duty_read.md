---
description: "atrion API lease_form_duty_read (GET /lease_form_duties/{id}): Reads one area where the form for the initial rent is required by its id with all fields the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_read

`GET /api/atrion/v1/lease_form_duties/{id}`

Reads one area where the form for the initial rent is required by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `lease_form_duty_read` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_form_duty.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
