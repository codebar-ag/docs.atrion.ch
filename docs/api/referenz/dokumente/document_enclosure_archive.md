---
description: "atrion API document_enclosure_archive (POST /document_enclosures/{id}/archive): Archiviert eine Beilage."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_archive

`POST /api/atrion/v1/document_enclosures/{id}/archive`

Archiviert eine Beilage. Der Datensatz bleibt gespeichert und lässt sich wiederherstellen; nichts wird gelöscht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_enclosure_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `document_enclosure.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
