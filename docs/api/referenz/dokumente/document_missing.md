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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `limit` | integer |  | Anzahl Einträge in der Antwort; Standard 50. |
| `mandate` | uuid |  | Nur dieses Mandat, mit allen seinen Datensätzen. |
| `offset` | integer |  | Einträge, die ausgelassen werden, für die nächste Seite. |
| `record` | object |  | Nur dieser Datensatz: ein Mandat, eine Liegenschaft oder ein Objekt. |
| `record.id` | uuid | ja | Id des Datensatzes. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | ja | Art des Datensatzes. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Nur dieser Status. |
