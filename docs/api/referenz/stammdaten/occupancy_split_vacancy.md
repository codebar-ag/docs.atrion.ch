---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Changes the vacancy of a unit from a day: the vacancy of that day ends the day before …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. Only vacancies; «let» comes from a lease, never by hand.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `occupancy_split_vacancy` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `occupancy.split_vacancy` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `available_from` | date |  | From when the unit can be let. |
| `date_start` | date | ja | First day of the new vacancy; may lie in the future. |
| `note` | string |  | Note on the new vacancy. |
| `planned_end` | date |  | The new vacancy is planned until then, e.g. renovation until 30 June. |
| `vacancy_reason` | Wert: Id oder Code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | ja | Reason of the new vacancy: id or code, e.g. renovation. |
