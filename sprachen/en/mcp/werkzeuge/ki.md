---
description: "atrion MCP tools for AI: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# AI

AI providers, their uses and the token usage. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `ai_provider_archive` | writing | atrion Administrator | Archives an AI provider. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | writing | atrion Administrator | Asks the AI provider for its models (GET <url>/models) and stores status, time and models. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | writing | atrion Administrator | Removes the key of an AI provider; uses that need it are no longer ready. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | writing | atrion Administrator | Creates an AI provider. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | reading | atrion Administrator | Reads one AI provider by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | reading | atrion Administrator | Searches ai providers by filter, free text and sort. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | writing | atrion Administrator | Sets or replaces the key of an AI provider and checks the provider right away. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | writing | atrion Administrator | Changes fields of an AI provider. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_use_credentials` | writing | atrion Administrator | Gives a client what it needs to call the AI provider of a use itself: provider, model and the key, sealed to a one-time public key of the client (HPKE). ([REST](../../api/referenz/ki/ai_use_credentials.md)) |
| `ai_use_read` | reading | atrion Administrator | Reads one AI use by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | reading | atrion Administrator | Searches ai uses by filter, free text and sort. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | writing | atrion Administrator | Changes fields of an AI use. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_read` | reading | atrion Administrator | Reads one AI token usage by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_record` | writing | atrion Administrator | Logs one call of an AI provider a client made itself: use, provider, model and the tokens of question and answer, and if the client sends them status, duration, question, answer, error and the record it was about. ([REST](../../api/referenz/ki/ai_usage_record.md)) |
| `ai_usage_search` | reading | atrion Administrator | Searches ai usages by filter, free text and sort. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
