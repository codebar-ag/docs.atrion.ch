---
description: "atrion API document_generate_many (POST /op/document.generate_many): Erzeugt bis zu 20 Dokumente auf einmal, alle oder keines, z. B. den Mietvertrag einer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate_many

`POST /api/atrion/v1/op/document.generate_many`

Erzeugt bis zu 20 Dokumente auf einmal, alle oder keines, z. B. den Mietvertrag einer Wohnung und jenen ihres Parkplatzes. Jeder Datensatz erhält ein eigenes Dokument, wie bei document.generate.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_generate_many` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.generate_many` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `documents` | Liste von object | ja | Die Dokumente, jedes mit seiner Vorlage und seinem Datensatz. |
