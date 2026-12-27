---
description: "atrion API document_create (POST /documents): Creates a document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_create

`POST /api/atrion/v1/documents`

Creates a document. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `document_create` |
| Right | atrion User |
| Type | writing |
| Operation | `document.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `links` | List of object | yes | Records of one mandate the document belongs to; the first one is the main one. |
| `content` | string |  | The file in base64. On update it becomes the new version; the earlier ones are kept. |
| `media_type` | string |  | Media type of the file, e.g. application/pdf; recognised from the file when left out. |
| `name` | string | yes | File name with its extension, e.g. Hausordnung.pdf. |
| `type` | Value: id or code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) | yes | Document type: id or code of atrion.document.type, e.g. house_rules. |
| `date` | date |  | Date of the document; default today. |
| `valid_until` | date |  | Last day the document is valid. |
| `sender` | Value: id or code |  | Party that sent the document: its id. |
