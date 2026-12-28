---
description: "atrion API ai_usage_calculate_costs (POST /op/ai_usage.calculate_costs): Berechnet die Kosten der Aufrufe, die keine haben (cost_state missing) und für die …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_calculate_costs

`POST /api/atrion/v1/op/ai_usage.calculate_costs`

Berechnet die Kosten der Aufrufe, die keine haben (cost_state missing) und für die es jetzt einen Preis in der Preisliste gibt. Vorhandene Kosten ändern sich nie. Nur ein Systemadministrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_usage_calculate_costs` |
| Recht | base.group_system |
| Art | schreibend |
| Operation | `ai_usage.calculate_costs` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
