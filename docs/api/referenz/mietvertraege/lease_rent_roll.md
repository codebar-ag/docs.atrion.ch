---
description: "atrion API lease_rent_roll (POST /op/lease.rent_roll): Der Mieterspiegel an einem Stichtag: jedes Objekt mit Mietpartei, Mietzinsen, Differenz zum …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_rent_roll

`POST /api/atrion/v1/op/lease.rent_roll`

Der Mieterspiegel an einem Stichtag: jedes Objekt mit Mietpartei, Mietzinsen, Differenz zum Soll-Mietzins und Referenzzinssatz oder warum und seit wann es leer steht, mit den Summen. Beantwortet, wer seit wann in einem Objekt wohnt (text: 12/101) und was eine Liegenschaft oder ein Mandat einbringt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_rent_roll` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease.rent_roll` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `at` | date |  | Stichtag, auch in der Vergangenheit oder Zukunft; Standard heute. |
| `limit` | integer |  | Anzahl Objekte in der Antwort; Standard 50. |
| `mandate` | uuid |  | Nur die Objekte dieses Mandats. |
| `offset` | integer |  | Objekte, die übersprungen werden, für die nächste Seite. |
| `property` | uuid |  | Nur die Objekte dieser Liegenschaft. |
| `state` | string: `let`, `notice`, `vacant`, `owner_occupied` |  | Nur Objekte mit diesem Status am Stichtag. |
| `text` | string |  | Nur Objekte, deren Nummer oder Mietpartei dies enthält, z. B. 12/101. |
| `unit` | uuid |  | Nur dieses Objekt. |
