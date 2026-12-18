---
description: "atrion API unit_archive (POST /units/{id}/archive): Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. Nothing is deleted. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `unit.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | First day the unit no longer exists, today or earlier; default today. Its occupancy ends the day before. |
| `reason` | string | ja | Why, e.g. merged with 12/102. |
