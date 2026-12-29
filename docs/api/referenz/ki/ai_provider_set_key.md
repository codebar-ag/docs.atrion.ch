---
description: "atrion API ai_provider_set_key (POST /ai_providers/{id}/set_key): Setzt oder ersetzt den Schlüssel eines KI-Providers und prüft den Provider gleich."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_set_key

`POST /api/atrion/v1/ai_providers/{id}/set_key`

Setzt oder ersetzt den Schlüssel eines KI-Providers und prüft den Provider gleich. Der Schlüssel wird verschlüsselt gespeichert und nie mehr angezeigt. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_provider_set_key` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_provider.set_key` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `api_key` | string | ja | Schlüssel des Providers; verschlüsselt gespeichert, nie mehr angezeigt. |
