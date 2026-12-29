---
description: "atrion API document_target_create (POST /document_targets): Creates a required document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_create

`POST /api/atrion/v1/document_targets`

Creates a required document. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `document_target_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `document_target.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `kind` | string: `mandate`, `property`, `unit` | yes | Kind of record that should have the document: mandate, property or unit. |
| `notice_days` | integer |  | Days before the end of its validity from which the document counts as ending; default 60. |
| `type` | Value: id or code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) | yes | Document type: id or code of atrion.document.type, e.g. insurance. |
