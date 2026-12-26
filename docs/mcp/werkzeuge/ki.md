---
description: "MCP-Werkzeuge von atrion für KI: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# KI

KI-Provider, ihre Verwendungen und der Token-Verbrauch. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `ai_provider_archive` | schreibend | atrion Administrator | Archiviert einen KI-Provider. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | schreibend | atrion Administrator | Fragt den KI-Provider nach seinen Modellen (GET <url>/models) und speichert Status, Zeit und Modelle. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | schreibend | atrion Administrator | Entfernt den Schlüssel eines KI-Providers; Verwendungen, die ihn brauchen, sind nicht mehr bereit. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | schreibend | atrion Administrator | Legt einen KI-Provider an. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | lesend | atrion Administrator | Liest einen KI-Provider über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lesend | atrion Administrator | Sucht KI-Provider nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | schreibend | atrion Administrator | Setzt oder ersetzt den Schlüssel eines KI-Providers und prüft den Provider gleich. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | schreibend | atrion Administrator | Ändert Felder des KI-Providers. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_use_credentials` | schreibend | atrion Administrator | Gibt einem Client, was er braucht, um den KI-Provider einer Verwendung selbst aufzurufen: Provider, Modell und den Schlüssel, versiegelt für einen einmaligen öffentlichen Schlüssel des Clients (HPKE). ([REST](../../api/referenz/ki/ai_use_credentials.md)) |
| `ai_use_read` | lesend | atrion Administrator | Liest eine KI-Verwendung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lesend | atrion Administrator | Sucht KI-Verwendungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | schreibend | atrion Administrator | Ändert Felder der KI-Verwendung. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_read` | lesend | atrion Administrator | Liest einen Eintrag des Token-Verbrauchs über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_record` | schreibend | atrion Administrator | Protokolliert einen Aufruf eines KI-Providers, den ein Client selbst gemacht hat: Verwendung, Provider, Modell und die Tokens von Frage und Antwort, dazu, falls der Client sie schickt, Status, Dauer, Frage, Antwort, Fehler und den Datensatz, um den es ging. ([REST](../../api/referenz/ki/ai_usage_record.md)) |
| `ai_usage_search` | lesend | atrion Administrator | Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
