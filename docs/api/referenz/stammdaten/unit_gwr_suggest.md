---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Proposes the EWID of the units of a building that have a type with EWID and none yet: the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. A pair that is the only best for both with a score of at least 0.9 is taken with apply (and the empty dwelling numbers with it); the others wait on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_gwr_suggest` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit.gwr_suggest` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `apply` | boolean |  | Take every EWID that matches clearly. |
