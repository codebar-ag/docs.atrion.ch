---
description: "atrion MCP tools for AI: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# AI

AI providers, their uses and the token usage. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `ai_ask` | writing | atrion Administrator | Asks the AI provider atrion has for a use one question and returns the answer. ([REST](../../api/referenz/ki/ai_ask.md)) |
| `ai_provider_archive` | writing | atrion Administrator | Archives an AI provider. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | writing | atrion Administrator | Asks the AI provider for its models (GET <url>/models) and stores status, time and models. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | writing | atrion Administrator | Removes the key of an AI provider; uses that need it are no longer ready. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | writing | atrion Administrator | Creates an AI provider. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | reading | atrion Administrator | Reads one AI provider by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | reading | atrion Administrator | Searches AI providers by filter, free text and sort. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | writing | atrion Administrator | Sets or replaces the key of an AI provider and checks the provider right away. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | writing | atrion Administrator | Changes fields of an AI provider. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_provider_use_for_fitting` | writing | atrion Administrator | Chooses the AI provider for every use without a provider that it can serve. ([REST](../../api/referenz/ki/ai_provider_use_for_fitting.md)) |
| `ai_use_read` | reading | atrion Administrator | Reads one AI use by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | reading | atrion Administrator | Searches AI uses by filter, free text and sort. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | writing | atrion Administrator | Changes fields of an AI use. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_calculate_costs` | writing | atrion Administrator | Calculates the costs of the calls that have none (cost_state missing) and for which the price list has a price now. ([REST](../../api/referenz/ki/ai_usage_calculate_costs.md)) |
| `ai_usage_read` | reading | atrion Administrator | Reads one AI token usage by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_search` | reading | atrion Administrator | Searches AI usages by filter, free text and sort. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
| `ai_model_create` | writing | atrion Administrator | Creates an AI model. ([REST](../../api/referenz/ki/ai_model_create.md)) |
| `ai_model_read` | reading | atrion Administrator | Reads one AI model by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_model_read.md)) |
| `ai_model_search` | reading | atrion Administrator | Searches AI models by filter, free text and sort. ([REST](../../api/referenz/ki/ai_model_search.md)) |
| `ai_model_update` | writing | atrion Administrator | Changes fields of an AI model. ([REST](../../api/referenz/ki/ai_model_update.md)) |
| `ai_price_delete_mistake` | writing | atrion Administrator | Deletes a price captured by mistake, for good: only while no call was calculated with it. ([REST](../../api/referenz/ki/ai_price_delete_mistake.md)) |
| `ai_price_read` | reading | atrion Administrator | Reads one AI price by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_price_read.md)) |
| `ai_price_search` | reading | atrion Administrator | Searches AI prices by filter, free text and sort. ([REST](../../api/referenz/ki/ai_price_search.md)) |
| `ai_closing_close` | writing | atrion Administrator | Closes a month: holds its AI usage and costs for the invoice, for good. ([REST](../../api/referenz/ki/ai_closing_close.md)) |
| `ai_closing_read` | reading | atrion Administrator | Reads one monthly receipt of the AI usage by its id with all fields the API shows. ([REST](../../api/referenz/ki/ai_closing_read.md)) |
| `ai_closing_search` | reading | atrion Administrator | Searches AI closings by filter, free text and sort. ([REST](../../api/referenz/ki/ai_closing_search.md)) |
