---
description: "atrion API address_update (PATCH /addresses/{id}): Changes fields of a address."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_update

`PATCH /api/atrion/v1/addresses/{id}`

Changes fields of a address. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `address_update` |
| Right | atrion User |
| Type | writing |
| Operation | `address.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address_block_manual` | boolean |  | Keep the address block as typed; it is no longer generated. |
| `canton` | Value: id or code |  | State |
| `care_of` | string |  | c/o |
| `city` | string |  | City |
| `country` | Value: id or code |  | Country: its id or ISO 3166 code, e.g. CH; default CH. |
| `date_end` | date |  | Valid until |
| `date_start` | date |  | Valid from |
| `house_number` | string |  | House |
| `house_number_suffix` | string |  | For example a in 12a. |
| `name` | string |  | Recipient name if different. |
| `po_box` | string |  | Number of the PO box. |
| `reported_date` | date |  | When the change of address was reported. |
| `street` | string |  | Street Name |
| `street2` | string |  | Street2 |
| `type` | Value: id or code (`correspondence`, `invoice`, `delivery`, `payout`, `other`) |  | Kept in Odoo's own field type, which Odoo uses for invoice and delivery addresses. |
| `zip` | string |  | Zip |
