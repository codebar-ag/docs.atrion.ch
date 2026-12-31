---
description: "atrion API reference: AI. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# AI

AI providers, their uses and the token usage.

<div class="atrion-karten" markdown>
[**ai_ask** `POST /ai/ask` Asks the AI provider atrion has for a use one question and returns the answer.](ai_ask.md)
[**ai_provider_search** `GET /ai_providers` Searches AI providers by filter, free text and sort.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Creates an AI provider.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Reads one AI provider by its id with all fields the API shows.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Changes fields of an AI provider.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archives an AI provider.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Asks the AI provider for its models (GET <url>/models) and stores status, time and models.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Removes the key of an AI provider; uses that need it are no longer ready.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Sets or replaces the key of an AI provider and checks the provider right away.](ai_provider_set_key.md)
[**ai_provider_use_for_fitting** `POST /ai_providers/{id}/use_for_fitting` Chooses the AI provider for every use without a provider that it can serve.](ai_provider_use_for_fitting.md)
[**ai_use_search** `GET /ai_uses` Searches AI uses by filter, free text and sort.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Reads one AI use by its id with all fields the API shows.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Changes fields of an AI use.](ai_use_update.md)
[**ai_usage_search** `GET /ai_usages` Searches AI usages by filter, free text and sort.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Reads one AI token usage by its id with all fields the API shows.](ai_usage_read.md)
[**ai_usage_calculate_costs** `POST /op/ai_usage.calculate_costs` Calculates the costs of the calls that have none (cost_state missing) and for which the price list has a price now.](ai_usage_calculate_costs.md)
[**ai_model_search** `GET /ai_models` Searches AI models by filter, free text and sort.](ai_model_search.md)
[**ai_model_create** `POST /ai_models` Creates an AI model.](ai_model_create.md)
[**ai_model_read** `GET /ai_models/{id}` Reads one AI model by its id with all fields the API shows.](ai_model_read.md)
[**ai_model_update** `PATCH /ai_models/{id}` Changes fields of an AI model.](ai_model_update.md)
[**ai_price_search** `GET /ai_prices` Searches AI prices by filter, free text and sort.](ai_price_search.md)
[**ai_price_create** `POST /ai_prices` Creates an AI price.](ai_price_create.md)
[**ai_price_read** `GET /ai_prices/{id}` Reads one AI price by its id with all fields the API shows.](ai_price_read.md)
[**ai_price_update** `PATCH /ai_prices/{id}` Changes fields of an AI price.](ai_price_update.md)
[**ai_price_archive** `POST /ai_prices/{id}/archive` Archives an AI price.](ai_price_archive.md)
[**ai_price_delete_mistake** `POST /ai_prices/{id}/delete_mistake` Deletes a price captured by mistake, for good: only while no call was calculated with it.](ai_price_delete_mistake.md)
[**ai_closing_search** `GET /ai_closings` Searches AI closings by filter, free text and sort.](ai_closing_search.md)
[**ai_closing_read** `GET /ai_closings/{id}` Reads one monthly receipt of the AI usage by its id with all fields the API shows.](ai_closing_read.md)
[**ai_closing_close** `POST /op/ai_closing.close` Closes a month: holds its AI usage and costs for the invoice, for good.](ai_closing_close.md)
</div>
