---
description: "atrion API document_template_placeholders (POST /op/document_template.placeholders): Listet die Platzhalter auf, die eine Vorlage für eine Art von Datensatz …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_placeholders

`POST /api/atrion/v1/op/document_template.placeholders`

Listet die Platzhalter auf, die eine Vorlage für eine Art von Datensatz verwenden darf.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_template_placeholders` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document_template.placeholders` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` | ja | Art des Datensatzes, für den die Vorlage gilt. |
