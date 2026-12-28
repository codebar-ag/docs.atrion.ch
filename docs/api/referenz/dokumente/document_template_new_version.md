---
description: "atrion API document_template_new_version (POST /document_templates/{id}/new_version): Beginnt die nächste Version einer freigegebenen Vorlage mit demselben …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_new_version

`POST /api/atrion/v1/document_templates/{id}/new_version`

Beginnt die nächste Version einer freigegebenen Vorlage mit demselben Text, als Entwurf; Dokumente entstehen weiterhin aus der freigegebenen. Ein Entwurf bleibt, wie er ist. document_template.update macht dasselbe.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_template_new_version` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document_template.new_version` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
