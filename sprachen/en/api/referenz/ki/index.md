---
description: "atrion API reference: AI. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# AI

AI providers, their uses and the token usage.

<div class="atrion-karten" markdown>
[**ai_provider_search** `GET /ai_providers` Searches ai providers by filter, free text and sort.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Creates an AI provider.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Reads one AI provider by its id with all fields the API shows.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Changes fields of an AI provider.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archives an AI provider.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Asks the AI provider for its models (GET <url>/models) and stores status, time and models.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Removes the key of an AI provider; uses that need it are no longer ready.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Sets or replaces the key of an AI provider and checks the provider right away.](ai_provider_set_key.md)
[**ai_use_search** `GET /ai_uses` Searches ai uses by filter, free text and sort.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Reads one AI use by its id with all fields the API shows.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Changes fields of an AI use.](ai_use_update.md)
[**ai_use_credentials** `POST /op/ai_use.credentials` Gives a client what it needs to call the AI provider of a use itself: provider, model and the key, sealed to a one-time public key of the client (HPKE).](ai_use_credentials.md)
[**ai_usage_search** `GET /ai_usages` Searches ai usages by filter, free text and sort.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Reads one AI token usage by its id with all fields the API shows.](ai_usage_read.md)
[**ai_usage_record** `POST /op/ai_usage.record` Logs one call of an AI provider a client made itself: use, provider, model and the tokens of question and answer, and if the client sends them status, duration, question, answer, error and the record it was about.](ai_usage_record.md)
</div>
