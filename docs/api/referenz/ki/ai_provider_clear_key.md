---
description: "atrion API ai_provider_clear_key (POST /ai_providers/{id}/clear_key): Entfernt den Schlüssel eines KI-Providers; Verwendungen, die ihn brauchen, sind nicht …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_clear_key

`POST /api/atrion/v1/ai_providers/{id}/clear_key`

Entfernt den Schlüssel eines KI-Providers; Verwendungen, die ihn brauchen, sind nicht mehr bereit. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_provider_clear_key` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_provider.clear_key` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
