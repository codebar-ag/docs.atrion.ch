---
description: "atrion API gwr_search (POST /op/gwr.search): Durchsucht das eidgenössische Gebäude- und Wohnungsregister (GWR) nach EGID oder nach Strasse, Hausnummer und …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_search

`POST /api/atrion/v1/op/gwr.search`

Durchsucht das eidgenössische Gebäude- und Wohnungsregister (GWR) nach EGID oder nach Strasse, Hausnummer und PLZ, auch für ein Gebäude, das atrion noch nicht hat; ändert nichts. Für ein Gebäude in atrion building.gwr_lookup und unit.gwr_suggest verwenden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `gwr.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `egid` | integer |  | EGID; die Adresse wird dann nicht beachtet. |
| `house_number` | string |  | Hausnummer. |
| `street` | string |  | Strasse ohne Hausnummer. |
| `zip` | string |  | PLZ. |
