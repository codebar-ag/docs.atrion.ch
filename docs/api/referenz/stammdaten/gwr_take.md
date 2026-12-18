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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `choice` | integer |  | Die zu übernehmende EGID oder EWID unter den Kandidaten; Standard die beste. |
| `proposal` | uuid | ja | Id des Vorschlags, aus gwr.missing. |
