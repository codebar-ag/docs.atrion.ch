---
description: "atrion API document_template_preview (POST /document_templates/{id}/preview): Füllt den Arbeitstext einer Vorlage, auch eines Entwurfs, oder ihre …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_preview

`POST /api/atrion/v1/document_templates/{id}/preview`

Füllt den Arbeitstext einer Vorlage, auch eines Entwurfs, oder ihre freigegebene Version mit einem Datensatz und gibt das PDF zurück. Speichert nichts; document.generate erzeugt ein Dokument und legt es ab.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_template_preview` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document_template.preview` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Datum des Dokuments, Standard heute: Es nennt die Vermieterschaft dieses Tages. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Standard: die Sprache der Partei, der Mietpartei oder des Mandats. |
| `mandate` | uuid |  | Mandat, dessen Briefkopf es bekommt; nur bei einer Vorlage für eine Partei nötig. |
| `record` | uuid | ja | Id des Datensatzes, mit dem es gefüllt wird: je nach Vorlage ein Mandat, eine Liegenschaft, ein Objekt, ein Mietvertrag oder eine Partei. |
| `released` | boolean |  | True: die freigegebene Version statt des Arbeitstexts. |
