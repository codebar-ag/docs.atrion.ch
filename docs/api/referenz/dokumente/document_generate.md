---
description: "atrion API document_generate (POST /op/document.generate): Erzeugt ein Dokument aus einer freigegebenen Vorlage und legt es sofort als PDF/A ab, mit der …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate

`POST /api/atrion/v1/op/document.generate`

Erzeugt ein Dokument aus einer freigegebenen Vorlage und legt es sofort als PDF/A ab, mit der Referenz auf der Seite, seiner Art und den Datensätzen, zu denen es gehört. Abgelehnt, solange ein Platzhalter keinen Wert hat; document_template.preview mit released zeigt es vorher. Danach ändert es sich nie.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_generate` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.generate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Datum des Dokuments; Standard heute. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Standard: die Sprache der Partei, der Mietpartei oder des Mandats. |
| `mandate` | uuid |  | Mandat, zu dem das Dokument einer Partei gehört und dessen Briefkopf es bekommt; bei einer Partei Pflicht. Jeder andere Datensatz hat sein eigenes Mandat, ein anderes lehnt atrion ab. |
| `record` | uuid | ja | Id des Datensatzes, für den es erstellt wird: je nach Vorlage ein Mandat, eine Liegenschaft, ein Objekt, ein Mietvertrag oder eine Partei. |
| `template` | uuid | ja | Freigegebene Vorlage; ihre Dokumentart und ihr Layout gelten. |
