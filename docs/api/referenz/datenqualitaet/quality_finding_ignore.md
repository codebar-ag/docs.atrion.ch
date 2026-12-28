---
description: "atrion API quality_finding_ignore (POST /quality_findings/{id}/ignore): Verwirft einen aktiven Befund: Er bleibt aus der offenen Liste, auch wenn ihn ein …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_ignore

`POST /api/atrion/v1/quality_findings/{id}/ignore`

Verwirft einen aktiven Befund: Er bleibt aus der offenen Liste, auch wenn ihn ein späterer Lauf wieder findet. Bei einem Vorschlag aus dem GWR fehlt die Id weiter, bis das Gebäude oder Objekt erneut nachgeschlagen wird.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `quality_finding_ignore` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `quality_finding.ignore` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
