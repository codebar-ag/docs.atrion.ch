---
description: "atrion API data_reset (POST /op/data.reset): Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_reset

`POST /api/atrion/v1/op/data.reset`

Deletes all business data of atrion before go-live: memberships, mandates with their company, parties, contacts with addresses, communications and bank accounts, and the management units and industries the import brought. Numbering starts again. Users, settings, API clients, Odoo contacts and the audit stay. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `data_reset` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `data.reset` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `database` | string | yes | Name of the database, as a confirmation that the right atrion is meant. |
