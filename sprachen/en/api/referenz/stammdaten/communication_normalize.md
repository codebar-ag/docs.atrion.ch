---
description: "atrion API communication_normalize (POST /op/communication.normalize): Formats and checks phone numbers and email addresses exactly like atrion does when a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# communication_normalize

`POST /api/atrion/v1/op/communication.normalize`

Formats and checks phone numbers and email addresses exactly like atrion does when a contact saves them: numbers in E.164 by the country, email addresses in lower case. Changes nothing.

| Property | Value |
|---|---|
| MCP tool | `communication_normalize` |
| Right | atrion User |
| Type | reading |
| Operation | `communication.normalize` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | List of object | yes | The values, at most 500. |
