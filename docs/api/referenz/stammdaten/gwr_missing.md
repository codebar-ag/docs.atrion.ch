---
description: "atrion API gwr_missing (POST /op/gwr.missing): The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. Take a proposal with gwr.take, drop it with gwr.dismiss.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_missing` |
| Recht | atrion User |
| Art | lesend |
| Operation | `gwr.missing` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `kind` | string: `egid`, `ewid` |  | Only buildings (egid) or only units (ewid). |
| `limit` | integer |  | At most this many entries. |
| `mandate` | uuid |  | Only this mandate: its id. |
| `offset` | integer |  | Skip this many entries. |
