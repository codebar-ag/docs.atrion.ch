---
description: "atrion API document_template_release (POST /document_templates/{id}/release): Gibt den Arbeitstext einer Vorlage frei: Ab jetzt entstehen Dokumente daraus."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_release

`POST /api/atrion/v1/document_templates/{id}/release`

Gibt den Arbeitstext einer Vorlage frei: Ab jetzt entstehen Dokumente daraus. Eine freigegebene Version ändert sich nie; document_template.update beginnt die nächste. Abgelehnt, solange der Text einen unbekannten Platzhalter enthält.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_template_release` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `document_template.release` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
