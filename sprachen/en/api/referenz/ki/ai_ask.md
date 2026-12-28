---
description: "atrion API ai_ask (POST /ai/ask): Asks the AI provider atrion has for a use one question and returns the answer."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Asks the AI provider atrion has for a use one question and returns the answer. atrion calls the provider itself, so no client ever needs a key. The model has no tools and changes nothing. Personal data only for a use that may send it. Counts towards the limits per day of the use. It is in the token usage, with question and answer only for keep_content. Only atrion Administrator with a key that may write. The answer can take up to two minutes. Without an answer the error has a reason: too_large (the question or its answer is too long for the model: ask for less at once), quota (the limits per day of the use or the credit at the provider are used up), busy (the provider has too much to do), declined (the model or its content filter refuses the question), unavailable (the provider cannot be reached, fails or refuses the key: later again). retry_after says in how many seconds to ask again, when that is known: what the provider names, or the time until midnight in Switzerland for the limits per day. No reason: the answer came but cannot be used. A use that is not ready gives ai-not-configured with its not_ready_reason as reason and what to do as detail.

| Property | Value |
|---|---|
| MCP tool | `ai_ask` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai.ask` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `keep_content` | boolean |  | Keep question and answer in the token usage, without keys, for the days set in atrion › Settings; that setting can also say that only the counts are kept. By default only the counts are kept. |
| `prompt` | string | yes | The question with everything it is about. It goes to the provider as it is. |
| `purpose` | string | yes | Which helper asks: the code of an AI use (ai_use.search), e.g. import_assist or general. Several helpers of one use name themselves behind a colon, e.g. import_assist:chat; the token usage shows it. |
| `record_label` | string |  | What the question is about in the client's words, e.g. a record of an import that is not in atrion yet. The token usage shows it for the same days. |
| `schema` | object |  | JSON schema (an object) of the wanted answer; then data holds the answer. Every object in it needs additionalProperties false and all its properties under required. Without it the answer is free text. |
| `system` | string | yes | Instructions for the model: who it is, what to do, what not. |
