---
description: "atrion API ai_provider_check (POST /ai_providers/{id}/check): Fragt den KI-Provider nach seinen Modellen (GET <url>/models) und speichert Status, Zeit und …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_check

`POST /api/atrion/v1/ai_providers/{id}/check`

Fragt den KI-Provider nach seinen Modellen (GET <url>/models) und speichert Status, Zeit und Modelle. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_provider_check` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_provider.check` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
