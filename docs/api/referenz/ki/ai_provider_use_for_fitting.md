---
description: "atrion API ai_provider_use_for_fitting (POST /ai_providers/{id}/use_for_fitting): Wählt den KI-Provider für jede Verwendung ohne Provider, die er bedienen kann."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_use_for_fitting

`POST /api/atrion/v1/ai_providers/{id}/use_for_fitting`

Wählt den KI-Provider für jede Verwendung ohne Provider, die er bedienen kann. Eine Verwendung, in der atrion von selbst fragt, bleibt aus: Ihren Provider wählst du mit ai_use.update. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_provider_use_for_fitting` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_provider.use_for_fitting` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
