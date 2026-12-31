---
description: "atrion API kai_configure (POST /op/kai.configure): Changes the configuration of Kai."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configure

`POST /api/atrion/v1/op/kai.configure`

Changes the configuration of Kai. What is left out stays as it is. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `kai_configure` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `kai.configure` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `access` | string: `user`, `admin` |  | Who may ask. |
| `accounting` | boolean |  | Kai reads invoices, payments, open items and balances. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` or null |  | Whose cantonal rules count then; null: all of the country. |
| `country` | string: `CH` |  | Whose law counts when a question is about no property. A canton of another country goes. |
| `documents` | boolean |  | Kai finds and reads documents. |
| `inbox` | boolean |  | Kai reads the inbox and the messages on the records. |
| `mcp` | boolean |  | Kai answers over MCP too. |
| `model` | string |  | The chat model Kai answers with, of a provider that is reachable and may get personal data. |
| `provider` | uuid |  | Provider of the model; needed only when several offer a model of this name. |
| `records` | boolean |  | Kai looks up the data of atrion with the rights of the person who asks. |
| `sorting` | boolean |  | The model sorts the passages found; one more call to the provider for every question. |
| `web` | boolean |  | Kai searches the internet when its knowledge is not enough. |
