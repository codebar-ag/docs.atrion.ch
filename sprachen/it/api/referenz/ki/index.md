---
description: "Riferimento dell'API di atrion: IA. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

I provider di IA, i loro utilizzi e il consumo di token.

<div class="atrion-karten" markdown>
[**ai_ask** `POST /ai/ask` Pone una domanda al provider di IA che atrion ha per un utilizzo e restituisce la risposta.](ai_ask.md)
[**ai_provider_search** `GET /ai_providers` Cerca i provider di IA per filtro, testo libero e ordinamento.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Crea un provider di IA.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Legge un provider di IA tramite il suo id, con tutti i campi che l'API mostra.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Modifica campi del provider di IA.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archivia un provider di IA.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Chiede al provider di IA i suoi modelli (GET <url>/models) e salva stato, ora e modelli.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Rimuove la chiave di un provider di IA; gli utilizzi che ne hanno bisogno non sono più pronti.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Imposta o sostituisce la chiave di un provider di IA e verifica subito il provider.](ai_provider_set_key.md)
[**ai_provider_use_for_fitting** `POST /ai_providers/{id}/use_for_fitting` Sceglie il provider di IA per ogni utilizzo senza provider che può servire.](ai_provider_use_for_fitting.md)
[**ai_use_search** `GET /ai_uses` Cerca gli utilizzi dell'IA per filtro, testo libero e ordinamento.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Legge un utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Modifica campi dell'utilizzo dell'IA.](ai_use_update.md)
[**ai_usage_search** `GET /ai_usages` Cerca le voci del consumo di token per filtro, testo libero e ordinamento.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Legge una voce del consumo di token tramite il suo id, con tutti i campi che l'API mostra.](ai_usage_read.md)
[**ai_usage_calculate_costs** `POST /op/ai_usage.calculate_costs` Calcola i costi delle chiamate che non ne hanno (cost_state missing) e per le quali il listino ha ora un prezzo.](ai_usage_calculate_costs.md)
[**ai_model_search** `GET /ai_models` Cerca i modelli di IA per filtro, testo libero e ordinamento.](ai_model_search.md)
[**ai_model_create** `POST /ai_models` Crea un modello di IA.](ai_model_create.md)
[**ai_model_read** `GET /ai_models/{id}` Legge un modello di IA tramite il suo id, con tutti i campi che l'API mostra.](ai_model_read.md)
[**ai_model_update** `PATCH /ai_models/{id}` Modifica campi del modello di IA.](ai_model_update.md)
[**ai_price_search** `GET /ai_prices` Cerca i prezzi dell'IA per filtro, testo libero e ordinamento.](ai_price_search.md)
[**ai_price_create** `POST /ai_prices` Crea un prezzo dell'IA.](ai_price_create.md)
[**ai_price_read** `GET /ai_prices/{id}` Legge un prezzo dell'IA tramite il suo id, con tutti i campi che l'API mostra.](ai_price_read.md)
[**ai_price_update** `PATCH /ai_prices/{id}` Modifica campi del prezzo dell'IA.](ai_price_update.md)
[**ai_price_archive** `POST /ai_prices/{id}/archive` Archivia un prezzo dell'IA.](ai_price_archive.md)
[**ai_price_delete_mistake** `POST /ai_prices/{id}/delete_mistake` Elimina definitivamente un prezzo registrato per errore: solo finché nessuna chiamata è stata calcolata con esso.](ai_price_delete_mistake.md)
[**ai_closing_search** `GET /ai_closings` Cerca i giustificativi mensili dell'utilizzo dell'IA per filtro, testo libero e ordinamento.](ai_closing_search.md)
[**ai_closing_read** `GET /ai_closings/{id}` Legge un giustificativo mensile dell'utilizzo dell'IA tramite il suo id, con tutti i campi che l'API mostra.](ai_closing_read.md)
[**ai_closing_close** `POST /op/ai_closing.close` Chiude un mese: fissa definitivamente il suo utilizzo dell'IA e i costi per la fattura.](ai_closing_close.md)
</div>
