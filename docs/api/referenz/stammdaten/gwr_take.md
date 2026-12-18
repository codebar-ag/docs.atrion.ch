---
description: "atrion API gwr_take (POST /op/gwr.take): Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. Without choice the best candidate is taken.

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
| `choice` | integer |  | The EGID or EWID to take among the candidates; default the best one. |
| `proposal` | uuid | ja | Id of the proposal, from gwr.missing. |
