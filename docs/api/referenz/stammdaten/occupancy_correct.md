---
description: "atrion API occupancy_correct (POST /occupancies/{id}/correct): Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_correct

`POST /api/atrion/v1/occupancies/{id}/correct`

Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. The occupancies stay without gaps.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `occupancy_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `occupancy.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `available_from` | date oder null |  | Corrected available from; null removes it. |
| `correction_note` | string | ja | Why the occupancy is corrected. |
| `date_start` | date |  | Corrected first day; the previous occupancy ends the day before. |
| `planned_end` | date oder null |  | Corrected planned end; null removes it. |
| `vacancy_reason` | Wert: Id oder Code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Corrected reason: id or code. |
