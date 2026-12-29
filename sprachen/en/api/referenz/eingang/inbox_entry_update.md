---
description: "atrion API inbox_entry_update (PATCH /inbox_entries/{id}): Changes fields of an inbox entry."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_update

`PATCH /api/atrion/v1/inbox_entries/{id}`

Changes fields of an inbox entry. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_update` |
| Right | atrion_inbox.group_inbox |
| Type | writing |
| Operation | `inbox_entry.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `building` | Value: id or code |  | Building; its property and mandate follow. |
| `date` | date |  | Date of the document. |
| `document_type` | Value: id or code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Document type: id or code of atrion.document.type, e.g. termination. |
| `mandate` | Value: id or code |  | Mandate. |
| `name` | string |  | File name with its extension. On update null lets atrion name it again. |
| `new_version_of` | Value: id or code |  | Document this file is a new version of: it is filed there and needs nothing else. |
| `party` | Value: id or code |  | Party the document belongs to, e.g. the tenant. |
| `property` | Value: id or code |  | Property; its mandate follows. |
| `scope` | string: `mandate`, `property` |  | property or mandate: the document concerns the whole of it, although its type usually needs a unit. |
| `sender` | Value: id or code |  | Party that sent the document. |
| `unit` | Value: id or code |  | Unit; its building, property and mandate follow. |
| `valid_until` | date |  | Last day the document is valid. |
