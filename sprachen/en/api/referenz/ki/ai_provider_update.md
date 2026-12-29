---
description: "atrion API ai_provider_update (PATCH /ai_providers/{id}): Changes fields of an AI provider."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_update

`PATCH /api/atrion/v1/ai_providers/{id}`

Changes fields of an AI provider. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `ai_provider_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `ai_provider.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `api_key` | string |  | Key of the provider, only as input: it is stored encrypted and never shown again. |
| `chat_model` | string |  | Chat model |
| `embedding_dimensions` | integer |  | Length of the vectors of the embedding model, e.g. 1536. |
| `embedding_model` | string |  | Embedding model |
| `image_model` | string |  | Model that creates or reads images, e.g. gpt-image-2. |
| `kind` | string: `openai`, `anthropic`, `azure`, `compatible` |  | Interface of the provider. Another one removes the key, unless api_key gives a new one. |
| `name` | string |  | Name |
| `ocr_model` | string |  | Model of Mistral that reads scans and photos (Document AI): mistral-ocr-latest at Mistral, at Azure Foundry the name of the deployment, e.g. mistral-document-ai-2512. |
| `personal_data_allowed` | boolean |  | The provider may receive values from records. Only with a data processing agreement. |
| `recipient_area` | string: `eea_ch`, `open` |  | Where the recipient commits itself to an area only, or to none. |
| `recipient_country` | Value: id or code |  | The country in which the recipient processes personal data; the information about a person names it. |
| `recipient_safeguard` | string |  | What protects the data outside Switzerland, for example the adequacy of the country (annex 1 DPO) or standard contractual clauses. |
| `sequence` | integer |  | Sequence |
| `speech_model` | string |  | Model that reads texts aloud, e.g. tts-1. |
| `transcription_model` | string |  | Model that turns speech into text, e.g. whisper-1. |
| `url` | string |  | Address of the API, public and with https. The key belongs to its server: an address on another one removes it, unless api_key gives a new one. The release for personal data ends too, unless personal_data_allowed comes with it. |
