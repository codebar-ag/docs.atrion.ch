---
description: "atrion API ai_ask (POST /ai/ask): Asks the AI provider atrion has for a use one question and returns the answer."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Asks the AI provider atrion has for a use one question and returns the answer. atrion calls the provider itself, so no client ever needs a key. The model has no tools and changes nothing. Personal data only for a use that may send it. Counts towards the calls per day of the use and is in the token usage, without question and answer. Only atrion Administrator with a key that may write. The answer can take two minutes. A use that is not ready gives ai-not-configured with its not_ready_reason as reason and what to do as detail.

| Property | Value |
|---|---|
| MCP tool | `ai_ask` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai.ask` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error the request runs again. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `prompt` | string | yes | The question with everything it is about. It goes to the provider as it is. |
| `purpose` | string | yes | Which helper asks: the code of an AI use (ai_use.search), e.g. import_assist or general. Several helpers of one use name themselves behind a colon, e.g. import_assist:chat; the token usage shows it. |
| `schema` | object |  | JSON schema (an object) of the wanted answer; then data holds the answer. Every object in it needs additionalProperties false and all its properties under required. Without it the answer is free text. |
| `system` | string | yes | Instructions for the model: who it is, what to do, what not. |
