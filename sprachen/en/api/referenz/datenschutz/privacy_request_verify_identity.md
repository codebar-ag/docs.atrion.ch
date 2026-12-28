---
description: "atrion API privacy_request_verify_identity (POST /privacy_requests/{id}/verify_identity): Records how the identity of the person was checked."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_verify_identity

`POST /api/atrion/v1/privacy_requests/{id}/verify_identity`

Records how the identity of the person was checked. Only then the information is created for the request and the request is completed.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_verify_identity` |
| Right | atrion_privacy.group_person_export |
| Type | writing |
| Operation | `privacy_request.verify_identity` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | Day of the check; default today. |
| `identity_check` | string: `id_document`, `known`, `callback`, `login`, `other` | yes | How the identity was checked. |
