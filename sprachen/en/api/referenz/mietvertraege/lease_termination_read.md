---
description: "atrion API lease_termination_read (GET /lease_terminations/{id}): Reads one termination of a lease by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_read

`GET /api/atrion/v1/lease_terminations/{id}`

Reads one termination of a lease by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `lease_termination_read` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_termination.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
