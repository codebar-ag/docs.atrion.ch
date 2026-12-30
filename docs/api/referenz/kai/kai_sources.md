---
description: "atrion API kai_sources (POST /op/kai.sources): Listet die Quellen im Wissen von Kai mit Art, Titel, Nummer, Herkunft, Datum und Status, die neusten zuerst, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Listet die Quellen im Wissen von Kai mit Art, Titel, Nummer, Herkunft, Datum und Status, die neusten zuerst, und wie viele es je Quellenart, Thema, Art, Herkunft, Status und Jahr gibt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_sources` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.sources` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `art` | string |  | Nur Quellen dieser Art, z. B. Gesetz: ihr Code aus filters.arts. |
| `descending` | boolean |  | Mit sort: in umgekehrter Reihenfolge. |
| `historical` | boolean |  | Auch was nicht mehr gilt; false lässt es weg, ausser status verlangt es. |
| `kind` | string |  | Nur Quellen dieser Art: ihr Code aus kinds. |
| `limit` | integer |  | Höchste Anzahl Quellen. |
| `offset` | integer |  | Anzahl Quellen, die übersprungen werden. |
| `origin` | string: `CH`, `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Nur Quellen vom Bund (CH) oder aus diesem Kanton. |
| `sort` | string: `art`, `title`, `number`, `origin`, `date`, `status` |  | Danach sortieren; ohne Angabe die neusten zuerst. Was es nicht hat, kommt zuletzt. |
| `status` | string: `current`, `partly_outdated`, `past`, `future`, `unchecked` |  | Nur Quellen mit diesem Status. |
| `text` | string |  | Wörter aus Titel, Nummer, Herkunft, Datum, Thema oder Autor. |
| `topic` | string |  | Nur Quellen zu diesem Thema: sein Code aus topics. |
| `year` | integer |  | Nur Quellen, deren Datum in diesem Jahr liegt. |
