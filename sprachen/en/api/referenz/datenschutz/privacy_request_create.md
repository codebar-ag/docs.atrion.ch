---
description: "atrion API privacy_request_create (POST /privacy_requests): Creates a privacy request."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_create

`POST /api/atrion/v1/privacy_requests`

Creates a privacy request. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_create` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `privacy_request.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, and for a dry run, the request runs again. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `contact` | Value: id or code | yes | The contact who asks, a person or a company. |
| `date_due` | date |  | 30 days after the receipt; later only when the person was told so. |
| `date_received` | date |  | Received on |
| `kind` | string: `access`, `rectification`, `erasure` |  | What the person asks for: information, or the correction or erasure of data. |
| `note` | string |  | Note |
| `responsible` | Value: id or code |  | Gets the due activity. |
