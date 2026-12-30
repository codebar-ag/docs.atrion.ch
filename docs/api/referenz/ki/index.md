---
description: "atrion API-Referenz: KI. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# KI

KI-Provider, ihre Verwendungen und der Token-Verbrauch.

<div class="atrion-karten" markdown>
[**ai_ask** `POST /ai/ask` Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück.](ai_ask.md)
[**ai_provider_search** `GET /ai_providers` Sucht KI-Provider nach Filter, Freitext und Sortierung.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Legt einen KI-Provider an.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Liest einen KI-Provider über die Id, mit allen Feldern, die die API zeigt.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Ändert Felder des KI-Providers.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archiviert einen KI-Provider.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Fragt den KI-Provider nach seinen Modellen (GET <url>/models) und speichert Status, Zeit und Modelle.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Entfernt den Schlüssel eines KI-Providers; Verwendungen, die ihn brauchen, sind nicht mehr bereit.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Setzt oder ersetzt den Schlüssel eines KI-Providers und prüft den Provider gleich.](ai_provider_set_key.md)
[**ai_provider_use_for_fitting** `POST /ai_providers/{id}/use_for_fitting` Wählt den KI-Provider für jede Verwendung ohne Provider, die er bedienen kann.](ai_provider_use_for_fitting.md)
[**ai_use_search** `GET /ai_uses` Sucht KI-Verwendungen nach Filter, Freitext und Sortierung.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Liest eine KI-Verwendung über die Id, mit allen Feldern, die die API zeigt.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Ändert Felder der KI-Verwendung.](ai_use_update.md)
[**ai_usage_search** `GET /ai_usages` Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Liest einen Eintrag des Token-Verbrauchs über die Id, mit allen Feldern, die die API zeigt.](ai_usage_read.md)
[**ai_usage_calculate_costs** `POST /op/ai_usage.calculate_costs` Berechnet die Kosten der Aufrufe, die keine haben (cost_state missing) und für die es jetzt einen Preis in der Preisliste gibt.](ai_usage_calculate_costs.md)
[**ai_model_search** `GET /ai_models` Sucht KI-Modelle nach Filter, Freitext und Sortierung.](ai_model_search.md)
[**ai_model_create** `POST /ai_models` Legt ein KI-Modell an.](ai_model_create.md)
[**ai_model_read** `GET /ai_models/{id}` Liest ein KI-Modell über die Id, mit allen Feldern, die die API zeigt.](ai_model_read.md)
[**ai_model_update** `PATCH /ai_models/{id}` Ändert Felder des KI-Modells.](ai_model_update.md)
[**ai_price_search** `GET /ai_prices` Sucht KI-Preise nach Filter, Freitext und Sortierung.](ai_price_search.md)
[**ai_price_create** `POST /ai_prices` Legt einen KI-Preis an.](ai_price_create.md)
[**ai_price_read** `GET /ai_prices/{id}` Liest einen KI-Preis über die Id, mit allen Feldern, die die API zeigt.](ai_price_read.md)
[**ai_price_update** `PATCH /ai_prices/{id}` Ändert Felder des KI-Preises.](ai_price_update.md)
[**ai_price_archive** `POST /ai_prices/{id}/archive` Archiviert einen KI-Preis.](ai_price_archive.md)
[**ai_price_delete_mistake** `POST /ai_prices/{id}/delete_mistake` Löscht einen irrtümlich erfassten Preis endgültig: nur solange kein Aufruf mit ihm berechnet wurde.](ai_price_delete_mistake.md)
[**ai_closing_search** `GET /ai_closings` Sucht Monatsbelege der KI-Nutzung nach Filter, Freitext und Sortierung.](ai_closing_search.md)
[**ai_closing_read** `GET /ai_closings/{id}` Liest einen Monatsbeleg der KI-Nutzung über die Id, mit allen Feldern, die die API zeigt.](ai_closing_read.md)
[**ai_closing_close** `POST /op/ai_closing.close` Schliesst einen Monat ab: hält seine KI-Nutzung und Kosten endgültig für die Rechnung fest.](ai_closing_close.md)
</div>
