---
description: "Strumenti MCP di atrion per IA: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

I provider di IA, i loro utilizzi e il consumo di token. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `ai_ask` | scrittura | atrion Administrator | Pone una domanda al provider di IA che atrion ha per un utilizzo e restituisce la risposta. ([REST](../../api/referenz/ki/ai_ask.md)) |
| `ai_provider_read` | lettura | atrion Administrator | Legge un provider di IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lettura | atrion Administrator | Cerca i provider di IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_use_read` | lettura | atrion Administrator | Legge un utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lettura | atrion Administrator | Cerca gli utilizzi dell'IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_usage_calculate_costs` | scrittura | atrion Administrator | Calcola i costi delle chiamate che non ne hanno (cost_state missing) e per le quali il listino ha ora un prezzo. ([REST](../../api/referenz/ki/ai_usage_calculate_costs.md)) |
| `ai_usage_read` | lettura | atrion Administrator | Legge una voce del consumo di token tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_search` | lettura | atrion Administrator | Cerca le voci del consumo di token per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
| `ai_model_read` | lettura | atrion Administrator | Legge un modello di IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_model_read.md)) |
| `ai_model_search` | lettura | atrion Administrator | Cerca i modelli di IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_model_search.md)) |
| `ai_price_archive` | scrittura | atrion Administrator | Archivia un prezzo dell'IA. ([REST](../../api/referenz/ki/ai_price_archive.md)) |
| `ai_price_create` | scrittura | atrion Administrator | Crea un prezzo dell'IA. ([REST](../../api/referenz/ki/ai_price_create.md)) |
| `ai_price_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un prezzo registrato per errore: solo finché nessuna chiamata è stata calcolata con esso. ([REST](../../api/referenz/ki/ai_price_delete_mistake.md)) |
| `ai_price_read` | lettura | atrion Administrator | Legge un prezzo dell'IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_price_read.md)) |
| `ai_price_search` | lettura | atrion Administrator | Cerca i prezzi dell'IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_price_search.md)) |
| `ai_price_update` | scrittura | atrion Administrator | Modifica campi del prezzo dell'IA. ([REST](../../api/referenz/ki/ai_price_update.md)) |
| `ai_closing_close` | scrittura | atrion Administrator | Chiude un mese: fissa definitivamente il suo utilizzo dell'IA e i costi per la fattura. ([REST](../../api/referenz/ki/ai_closing_close.md)) |
| `ai_closing_read` | lettura | atrion Administrator | Legge un giustificativo mensile dell'utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/ki/ai_closing_read.md)) |
| `ai_closing_search` | lettura | atrion Administrator | Cerca i giustificativi mensili dell'utilizzo dell'IA per filtro, testo libero e ordinamento. ([REST](../../api/referenz/ki/ai_closing_search.md)) |
