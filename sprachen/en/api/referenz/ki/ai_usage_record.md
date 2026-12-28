---
description: "atrion API ai_usage_record (POST /op/ai_usage.record): Logs one call of an AI provider a client made itself, with a key of its own: use, provider, model and …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_record

`POST /api/atrion/v1/op/ai_usage.record`

Logs one call of an AI provider a client made itself, with a key of its own: use, provider, model and the tokens of question and answer, and if the client sends them status, duration, question, answer, error and the record it was about. atrion removes keys and tokens from the texts, cuts them and empties them after the days set in AI › Settings (or keeps only the counts). The costs follow from the price list of atrion. Only atrion Administrator, the same right as ai.ask. A call of ai.ask is logged already.

| Property | Value |
|---|---|
| MCP tool | `ai_usage_record` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_usage.record` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error the request runs again. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_read_tokens` | integer |  | Part of input_tokens the provider read from its cache (OpenAI: cached_tokens, Anthropic: cache_read_input_tokens); they have a price of their own. |
| `cache_write_tokens` | integer |  | Part of input_tokens the provider wrote to its cache (OpenAI: cache_write_tokens, Anthropic: cache_creation_input_tokens). |
| `called_at` | date-time |  | When the provider was called (ISO 8601); empty: now. |
| `duration_ms` | integer |  | How long the call took, in milliseconds. |
| `error` | string |  | Why the call failed; kept like request, 2,000 characters. |
| `input_tokens` | integer | yes | Tokens of the question, cached ones included, as the provider counted them. |
| `model` | string | yes | The model that answered. |
| `output_tokens` | integer |  | Tokens of the answer (thinking included); 0 for an embedding. |
| `pages` | integer |  | Pages the provider read, for a model that charges per page (Mistral OCR: pages_processed). |
| `provider` | uuid | yes | Id of the provider that was called, one of ai_provider.search. |
| `provider_request_id` | string |  | Id the provider gave the call (e.g. chatcmpl-…, msg_…), to find it at the provider. |
| `record_id` | object |  | Id of that record: its UUID, or the number of an entry of a Swiss register. |
| `record_label` | string |  | What the call was about in the client's words, e.g. a record of the import that is not in atrion yet. |
| `record_model` | string |  | Technical name of the atrion record the call was about, e.g. res.partner. |
| `request` | string |  | What was sent to the provider (instructions and question), without the key. atrion removes what looks like a key or token, keeps 50,000 characters and empties it after the days set in AI › Settings. |
| `response` | string |  | What the provider answered; kept like request. |
| `source` | string |  | The app or function that called, e.g. importer. |
| `status` | string: `ok`, `error` |  | ok: the provider answered; error: it did not (an error status, no answer, a timeout). |
| `use` | string | yes | Code of the use the call was for, e.g. import_assist. |
