---
description: "Riferimento dell'API di atrion: IA. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

I provider di IA, i loro utilizzi e il consumo di token.

<div class="atrion-karten" markdown>
[**ai_provider_search** `GET /ai_providers` Cerca i provider di IA per filtro, testo libero e ordinamento.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Crea un provider di IA.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Legge un provider di IA tramite il suo id, con tutti i campi che l'API mostra.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Modifica campi del provider di IA.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archivia un provider di IA.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Chiede al provider di IA i suoi modelli (GET <url>/models) e salva stato, ora e modelli.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Rimuove la chiave di un provider di IA; gli utilizzi che ne hanno bisogno non sono più pronti.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Imposta o sostituisce la chiave di un provider di IA e verifica subito il provider.](ai_provider_set_key.md)
[**ai_use_search** `GET /ai_uses` Cerca gli utilizzi dell'IA per filtro, testo libero e ordinamento.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Legge un utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Modifica campi dell'utilizzo dell'IA.](ai_use_update.md)
[**ai_use_credentials** `POST /op/ai_use.credentials` Dà a un client ciò che gli serve per chiamare da solo il provider di IA di un utilizzo: provider, modello e chiave, sigillata per una chiave pubblica monouso del client (HPKE).](ai_use_credentials.md)
[**ai_usage_search** `GET /ai_usages` Cerca le voci del consumo di token per filtro, testo libero e ordinamento.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Legge una voce del consumo di token tramite il suo id, con tutti i campi che l'API mostra.](ai_usage_read.md)
[**ai_usage_record** `POST /op/ai_usage.record` Registra una chiamata a un provider di IA fatta da un client stesso: utilizzo, provider, modello e token di domanda e risposta e, se il client li invia, stato, durata, domanda, risposta, errore e il record interessato.](ai_usage_record.md)
</div>
