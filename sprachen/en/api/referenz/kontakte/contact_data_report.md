---
description: "atrion API contact_data_report (POST /contacts/{id}/data_report): Creates the complete information about a person under art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_data_report

`POST /api/atrion/v1/contacts/{id}/data_report`

Creates the complete information about a person under art. 25 of the Swiss data protection act: controllers, all personal data, uses, origin, recipients, retention and changes. The PDF is filed at the person and logged. Only for people with the right to export.

| Property | Value |
|---|---|
| MCP tool | `contact_data_report` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `contact.data_report` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `format` | string: `pdf`, `json` |  | pdf: the letter and the report as PDF, filed at the person. json: the data only, nothing is filed. |
| `language` | string: `de_CH`, `fr_CH`, `it_IT`, `en_GB` |  | Language of the information; default the one of the contact. |
| `request` | uuid |  | The request it answers, with a verified identity; the filed PDF is linked to it. |
