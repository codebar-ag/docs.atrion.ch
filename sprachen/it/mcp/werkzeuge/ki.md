---
description: "Strumenti MCP di atrion per IA: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

I provider di IA, i loro utilizzi e il consumo di token. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `ai_provider_archive` | scrittura | atrion Administrator | Archivia un provider di IA. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | scrittura | atrion Administrator | Chiede al provider di IA i suoi modelli (GET <url>/models) e salva stato, ora e modelli. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | scrittura | atrion Administrator | Rimuove la chiave di un provider di IA; gli utilizzi che ne hanno bisogno non sono più pronti. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | scrittura | atrion Administrator | Crea un provider di IA. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | lettura | atrion Administrator | Legge un provider di IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lettura | atrion Administrator | Cerca i provider di IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | scrittura | atrion Administrator | Imposta o sostituisce la chiave di un provider di IA e verifica subito il provider. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | scrittura | atrion Administrator | Modifica campi del provider di IA. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_use_credentials` | scrittura | atrion Administrator | Dà a un client ciò che gli serve per chiamare da solo il provider di IA di un utilizzo: provider, modello e chiave, sigillata per una chiave pubblica monouso del client (HPKE). ([REST](../../api/referenz/ki/ai_use_credentials.md)) |
| `ai_use_read` | lettura | atrion Administrator | Legge un utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lettura | atrion Administrator | Cerca gli utilizzi dell'IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | scrittura | atrion Administrator | Modifica campi dell'utilizzo dell'IA. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_read` | lettura | atrion Administrator | Legge una voce del consumo di token tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_record` | scrittura | atrion Administrator | Registra una chiamata a un provider di IA fatta da un client stesso: utilizzo, provider, modello e token di domanda e risposta e, se il client li invia, stato, durata, domanda, risposta, errore e il record interessato. ([REST](../../api/referenz/ki/ai_usage_record.md)) |
| `ai_usage_search` | lettura | atrion Administrator | Cerca le voci del consumo di token per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
