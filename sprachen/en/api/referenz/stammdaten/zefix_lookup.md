---
description: "atrion API zefix_lookup (POST /op/zefix.lookup): The details of one ZEFIX entry by its UID, with the legal address."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_lookup

`POST /api/atrion/v1/op/zefix.lookup`

The details of one ZEFIX entry by its UID, with the legal address. Uses the access set in atrion; changes nothing.

| Property | Value |
|---|---|
| MCP tool | `zefix_lookup` |
| Right | atrion User |
| Type | reading |
| Operation | `zefix.lookup` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `uid` | string | yes | UID, CHE-123.456.789. |
