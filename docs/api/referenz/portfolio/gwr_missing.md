---
description: "atrion API gwr_missing (POST /op/gwr.missing): Die Prüfliste der fehlenden GWR-Kennungen: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

Die Prüfliste fehlender GWR-Ids: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von Liegenschaften im Entwurf oder aktiv, je mit dem offenen Vorschlag aus building.gwr_lookup oder unit.gwr_suggest. Einen Vorschlag übernimmt gwr.take, quality_finding.ignore verwirft ihn.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_missing` |
| Recht | atrion User |
| Art | lesend |
| Operation | `gwr.missing` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `cursor` | string |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `kind` | string: `egid`, `ewid` |  | Nur Gebäude (egid) oder nur Objekte (ewid). |
| `limit` | integer |  | Einträge je Seite, höchstens 200. |
| `mandate` | uuid |  | Nur dieses Mandat: seine Id. |
