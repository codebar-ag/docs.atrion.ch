---
description: "atrion API record_history (POST /op/record.history): Was sich an einem Datensatz wann geändert hat: jedes Feld mit seinem Wert vorher und nachher, und …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_history

`POST /api/atrion/v1/op/record.history`

Was sich an einem Datensatz wann geändert hat: jedes Feld mit seinem Wert vorher und nachher, und Ereignisse wie eine Aktivierung. Nur Felder, die die Person lesen darf, und nie, wer sie geändert hat. Was heute gilt, steht im Datensatz selbst.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `record_history` |
| Recht | atrion User |
| Art | lesend |
| Operation | `record.history` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ja | Id des Datensatzes. |
| `limit` | integer |  | Höchstzahl Einträge, die neusten zuerst. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` | ja | Was der Datensatz ist. |
