---
description: "atrion API ai_use_credentials (POST /op/ai_use.credentials): Gives a client what it needs to call the AI provider of a use itself: provider, model and the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_credentials

`POST /api/atrion/v1/op/ai_use.credentials`

Gives a client what it needs to call the AI provider of a use itself: provider, model and the key, sealed to a one-time public key of the client (HPKE). Only atrion Administrator, only over REST with a key that may write; every call is logged. A use that is not ready gives ai-not-configured with its not_ready_reason as reason and what to do as detail.

| Property | Value |
|---|---|
| MCP tool | `ai_use_credentials` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_use.credentials` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string | yes | Code of the use, e.g. import_assist. |
| `recipient_key` | string | yes | Public X25519 key (32 bytes, Base64url) the client made for this one request. |
