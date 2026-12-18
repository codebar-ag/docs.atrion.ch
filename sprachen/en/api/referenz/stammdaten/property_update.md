---
description: "atrion API property_update (PATCH /properties/{id}): Changes fields of a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_update

`PATCH /api/atrion/v1/properties/{id}`

Changes fields of a property. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `property_update` |
| Right | atrion User |
| Type | writing |
| Operation | `property.update` version 1 |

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
| `city` | string |  | Place; for Switzerland the official locality of the postcode. |
| `country` | Value: id or code |  | Country: id or ISO code; default Switzerland. |
| `date_start` | date |  | Start of management; default today. |
| `egrid` | string |  | Federal land register id of the plot (EGRID): CH and 12 digits; unique. |
| `house_number` | string |  | House number. |
| `mandate` | Value: id or code |  | Mandate the property belongs to: its id. Changes only in draft. |
| `market_value` | number |  | Market value in the currency of the mandate. |
| `name` | string |  | Name of the property; «street number» when left out. |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Property number, unique in the whole instance, e.g. 12; proposed from the sequence when left out. No «/», which separates property and unit (12/101). |
| `street` | string |  | Street. |
| `tax_value` | number |  | Tax value in the currency of the mandate. |
| `type` | Value: id or code (`residential`, `commercial`, `mixed`, `parking`, `land`) |  | Kind of property: id or code of atrion.master.property.type. |
| `vat_option_art22` | boolean |  | Genuine option under art. 22 VAT Act («echt optiert» in Rimo R5); needs vat_option_start. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. |
| `vat_option_full` | boolean |  | The option covers the whole property: input tax share 100 %; needs vat_option_start. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act). |
| `zip` | string |  | Postcode. |
