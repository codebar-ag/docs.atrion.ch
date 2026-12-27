---
description: "atrion API ai_provider_create (POST /ai_providers): Creates an AI provider."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_create

`POST /api/atrion/v1/ai_providers`

Creates an AI provider. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `ai_provider_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_provider.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `api_key` | string |  | Key of the provider, only as input: it is stored encrypted and never shown again. |
| `name` | string | yes | Name |
| `kind` | string: `openai`, `anthropic`, `compatible` |  | Interface of the provider. OpenAI-compatible: any service with the OpenAI interface (Ollama, Qwen, own servers) at a public HTTPS address. |
| `url` | string |  | Address of the API without / at the end, e.g. https://api.openai.com/v1. |
| `chat_model` | string |  | Chat model |
| `embedding_model` | string |  | Embedding model |
| `embedding_dimensions` | integer |  | Length of the vectors of the embedding model, e.g. 1536. |
| `speech_model` | string |  | Model that reads texts aloud, e.g. tts-1. |
| `transcription_model` | string |  | Model that turns speech into text, e.g. whisper-1. |
| `image_model` | string |  | Model that creates or reads images, e.g. gpt-image-2. |
| `personal_data_allowed` | boolean |  | The provider may receive values from records. Only with a data processing agreement. |
| `sequence` | integer |  | Sequence |
