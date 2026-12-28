---
description: "atrion API document_text (POST /documents/{id}/text): Liest den Text eines Dokuments."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_text

`POST /api/atrion/v1/documents/{id}/text`

Liest den Text eines Dokuments, z. B. eines PDF, in Teilen von 8000 Zeichen. document.search findet das Dokument, auch über Wörter aus seinem Text.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_text` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document.text` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `offset` | integer |  | Wo es weitergeht: next_offset der vorherigen Antwort. |
