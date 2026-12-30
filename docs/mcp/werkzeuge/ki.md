---
description: "MCP-Werkzeuge von atrion für KI: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# KI

KI-Provider, ihre Verwendungen und der Token-Verbrauch. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `ai_ask` | schreibend | atrion Administrator | Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück. ([REST](../../api/referenz/ki/ai_ask.md)) |
| `ai_provider_archive` | schreibend | atrion Administrator | Archiviert einen KI-Provider. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | schreibend | atrion Administrator | Fragt den KI-Provider nach seinen Modellen (GET <url>/models) und speichert Status, Zeit und Modelle. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | schreibend | atrion Administrator | Entfernt den Schlüssel eines KI-Providers; Verwendungen, die ihn brauchen, sind nicht mehr bereit. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | schreibend | atrion Administrator | Legt einen KI-Provider an. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | lesend | atrion Administrator | Liest einen KI-Provider über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lesend | atrion Administrator | Sucht KI-Provider nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | schreibend | atrion Administrator | Setzt oder ersetzt den Schlüssel eines KI-Providers und prüft den Provider gleich. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | schreibend | atrion Administrator | Ändert Felder des KI-Providers. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_provider_use_for_fitting` | schreibend | atrion Administrator | Wählt den KI-Provider für jede Verwendung ohne Provider, die er bedienen kann. ([REST](../../api/referenz/ki/ai_provider_use_for_fitting.md)) |
| `ai_use_read` | lesend | atrion Administrator | Liest eine KI-Verwendung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lesend | atrion Administrator | Sucht KI-Verwendungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | schreibend | atrion Administrator | Ändert Felder der KI-Verwendung. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_calculate_costs` | schreibend | atrion Administrator | Berechnet die Kosten der Aufrufe, die keine haben (cost_state missing) und für die es jetzt einen Preis in der Preisliste gibt. ([REST](../../api/referenz/ki/ai_usage_calculate_costs.md)) |
| `ai_usage_read` | lesend | atrion Administrator | Liest einen Eintrag des Token-Verbrauchs über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_search` | lesend | atrion Administrator | Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
| `ai_model_create` | schreibend | atrion Administrator | Legt ein KI-Modell an. ([REST](../../api/referenz/ki/ai_model_create.md)) |
| `ai_model_read` | lesend | atrion Administrator | Liest ein KI-Modell über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_model_read.md)) |
| `ai_model_search` | lesend | atrion Administrator | Sucht KI-Modelle nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_model_search.md)) |
| `ai_model_update` | schreibend | atrion Administrator | Ändert Felder des KI-Modells. ([REST](../../api/referenz/ki/ai_model_update.md)) |
| `ai_price_delete_mistake` | schreibend | atrion Administrator | Löscht einen irrtümlich erfassten Preis endgültig: nur solange kein Aufruf mit ihm berechnet wurde. ([REST](../../api/referenz/ki/ai_price_delete_mistake.md)) |
| `ai_price_read` | lesend | atrion Administrator | Liest einen KI-Preis über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_price_read.md)) |
| `ai_price_search` | lesend | atrion Administrator | Sucht KI-Preise nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_price_search.md)) |
| `ai_closing_close` | schreibend | atrion Administrator | Schliesst einen Monat ab: hält seine KI-Nutzung und Kosten endgültig für die Rechnung fest. ([REST](../../api/referenz/ki/ai_closing_close.md)) |
| `ai_closing_read` | lesend | atrion Administrator | Liest einen Monatsbeleg der KI-Nutzung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_closing_read.md)) |
| `ai_closing_search` | lesend | atrion Administrator | Sucht Monatsbelege der KI-Nutzung nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_closing_search.md)) |
