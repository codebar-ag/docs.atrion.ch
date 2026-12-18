---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. With apply, one building found (or the egid chosen) gives EGID, year built and floors; otherwise the result waits on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `building_gwr_lookup` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `building.gwr_lookup` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `apply` | boolean |  | Take EGID, year built and floors when exactly one building is found or egid is given. |
| `egid` | integer |  | Look up this EGID instead of the building's own EGID or address, e.g. one of several found. |
