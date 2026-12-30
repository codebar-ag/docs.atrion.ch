---
description: "atrion API kai_configuration (POST /op/kai.configuration): Shows the configuration of Kai: its model, who may ask, whose law counts, what Kai may read, and …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configuration

`POST /api/atrion/v1/op/kai.configuration`

Shows the configuration of Kai: its model, who may ask, whose law counts, what Kai may read, and the state of its knowledge file. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `kai_configuration` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `kai.configuration` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
