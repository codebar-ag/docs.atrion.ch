---
description: "atrion API privacy_request_complete (POST /privacy_requests/{id}/complete): Completes a request once its answer has been sent."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_complete

`POST /api/atrion/v1/privacy_requests/{id}/complete`

Completes a request once its answer has been sent. It needs a verified identity and, by its kind, the information created for it (contact.data_report with request) or the result: a correction or erasure says what was done; an erasure needs the anonymised contact or data marked as disputed.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_complete` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `privacy_request.complete` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | Day the answer was sent; default today. |
| `result` | string |  | For a correction or erasure: what was done, and what stays for which reason. |
| `sent_by` | string: `post`, `registered`, `email`, `portal`, `handed` | yes | How the answer went out. |
