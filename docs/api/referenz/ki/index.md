---
description: "atrion API-Referenz: KI. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# KI

KI-Provider, ihre Verwendungen und der Token-Verbrauch.

<div class="atrion-karten" markdown>
[**ai_provider_search** `GET /ai_providers` Sucht KI-Provider nach Filter, Freitext und Sortierung.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Legt einen KI-Provider an.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Liest einen KI-Provider über die Id, mit allen Feldern, die die API zeigt.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Ändert Felder des KI-Providers.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archiviert einen KI-Provider.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Fragt den KI-Provider nach seinen Modellen (GET <url>/models) und speichert Status, Zeit und Modelle.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Entfernt den Schlüssel eines KI-Providers; Verwendungen, die ihn brauchen, sind nicht mehr bereit.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Setzt oder ersetzt den Schlüssel eines KI-Providers und prüft den Provider gleich.](ai_provider_set_key.md)
[**ai_use_search** `GET /ai_uses` Sucht KI-Verwendungen nach Filter, Freitext und Sortierung.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Liest eine KI-Verwendung über die Id, mit allen Feldern, die die API zeigt.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Ändert Felder der KI-Verwendung.](ai_use_update.md)
[**ai_use_credentials** `POST /op/ai_use.credentials` Gibt einem Client, was er braucht, um den KI-Provider einer Verwendung selbst aufzurufen: Provider, Modell und den Schlüssel, versiegelt für einen einmaligen öffentlichen Schlüssel des Clients (HPKE).](ai_use_credentials.md)
[**ai_usage_search** `GET /ai_usages` Sucht Einträge des Token-Verbrauchs nach Filter, Freitext und Sortierung.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Liest einen Eintrag des Token-Verbrauchs über die Id, mit allen Feldern, die die API zeigt.](ai_usage_read.md)
[**ai_usage_record** `POST /op/ai_usage.record` Protokolliert einen Aufruf eines KI-Providers, den ein Client selbst gemacht hat: Verwendung, Provider, Modell und die Tokens von Frage und Antwort, dazu, falls der Client sie schickt, Status, Dauer, Frage, Antwort, Fehler und den Datensatz, um den es ging.](ai_usage_record.md)
</div>
