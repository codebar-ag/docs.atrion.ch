---
description: "atrion API document_missing (POST /op/document.missing): Listet die Dokumente, die Datensätze haben sollen (document_target) und die fehlen, abgelaufen …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_missing

`POST /api/atrion/v1/op/document.missing`

Listet die Dokumente, die Datensätze haben sollen (document_target) und die fehlen, abgelaufen sind, bald ablaufen oder angefordert wurden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_missing` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document.missing` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `cursor` | string |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `limit` | integer |  | Einträge je Seite, höchstens 200. |
| `mandate` | uuid |  | Nur dieses Mandat, mit allen seinen Datensätzen. |
| `record` | object |  | Nur dieser Datensatz: ein Mandat, eine Liegenschaft oder ein Objekt. |
| `record.id` | uuid | ja | Id des Datensatzes. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | ja | Art des Datensatzes. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Nur dieser Status. |
