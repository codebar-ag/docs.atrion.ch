---
description: "atrion API quality_finding_ignore (POST /quality_findings/{id}/ignore): Verwirft einen aktiven Befund: Er bleibt aus der offenen Liste, solange ihn ein Lauf …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_ignore

`POST /api/atrion/v1/quality_findings/{id}/ignore`

Verwirft einen aktiven Befund: Er bleibt aus der offenen Liste, solange ihn ein Lauf mit denselben Tatsachen findet. Mit anderen ist er wieder aktiv, und erledigt, sobald er korrigiert ist. Bei einem Vorschlag aus dem GWR fehlt die Id weiter, bis das Gebäude oder Objekt erneut nachgeschlagen wird.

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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
