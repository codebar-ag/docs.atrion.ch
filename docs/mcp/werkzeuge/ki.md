---
description: "MCP-Werkzeuge von atrion für KI: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# KI

KI-Provider, ihre Verwendungen und der Token-Verbrauch. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `ai_ask` | schreibend | atrion Administrator | Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück. ([REST](../../api/referenz/ki/ai_ask.md)) |
| `ai_provider_read` | lesend | atrion Administrator | Liest einen KI-Provider über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lesend | atrion Administrator | Sucht KI-Provider nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_use_read` | lesend | atrion Administrator | Liest eine KI-Verwendung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lesend | atrion Administrator | Sucht KI-Verwendungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_usage_calculate_costs` | schreibend | atrion Administrator | Berechnet die Kosten der Aufrufe, die keine haben (cost_state missing) und für die es jetzt einen Preis in der Preisliste gibt. ([REST](../../api/referenz/ki/ai_usage_calculate_costs.md)) |
| `ai_usage_read` | lesend | atrion Administrator | Liest einen Eintrag des Token-Verbrauchs über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_search` | lesend | atrion Administrator | Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
| `ai_model_read` | lesend | atrion Administrator | Liest ein KI-Modell über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_model_read.md)) |
| `ai_model_search` | lesend | atrion Administrator | Sucht KI-Modelle nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_model_search.md)) |
| `ai_price_archive` | schreibend | atrion Administrator | Archiviert einen KI-Preis. ([REST](../../api/referenz/ki/ai_price_archive.md)) |
| `ai_price_create` | schreibend | atrion Administrator | Legt einen KI-Preis an. ([REST](../../api/referenz/ki/ai_price_create.md)) |
| `ai_price_delete_mistake` | schreibend | atrion Administrator | Löscht einen irrtümlich erfassten Preis endgültig: nur solange kein Aufruf mit ihm berechnet wurde. ([REST](../../api/referenz/ki/ai_price_delete_mistake.md)) |
| `ai_price_read` | lesend | atrion Administrator | Liest einen KI-Preis über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_price_read.md)) |
| `ai_price_search` | lesend | atrion Administrator | Sucht KI-Preise nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_price_search.md)) |
| `ai_price_update` | schreibend | atrion Administrator | Ändert Felder des KI-Preises. ([REST](../../api/referenz/ki/ai_price_update.md)) |
| `ai_closing_close` | schreibend | atrion Administrator | Schliesst einen Monat ab: hält seine KI-Nutzung und Kosten endgültig für die Rechnung fest. ([REST](../../api/referenz/ki/ai_closing_close.md)) |
| `ai_closing_read` | lesend | atrion Administrator | Liest einen Monatsbeleg der KI-Nutzung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_closing_read.md)) |
| `ai_closing_search` | lesend | atrion Administrator | Sucht Monatsbelege der KI-Nutzung nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_closing_search.md)) |
