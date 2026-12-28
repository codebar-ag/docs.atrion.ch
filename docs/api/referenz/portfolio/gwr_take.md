---
description: "atrion API gwr_take (POST /op/gwr.take): Übernimmt einen GWR-Vorschlag der Prüfliste: bei einem Gebäude EGID, Baujahr und Geschosse wie building.gwr_lookup, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Übernimmt einen GWR-Vorschlag der Prüfliste: bei einem Gebäude EGID, Baujahr und Geschosse wie building.gwr_lookup, bei einem Objekt die EWID und seine leeren Wohnungsnummern wie unit.gwr_suggest. Ohne choice wird der beste Kandidat übernommen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_take` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `gwr.take` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `choice` | integer |  | Die zu übernehmende EGID oder EWID unter den Kandidaten; Standard die beste. |
| `proposal` | uuid | ja | Id des Vorschlags, aus gwr.missing. |
