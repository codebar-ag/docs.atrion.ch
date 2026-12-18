---
description: "atrion API occupancy_correct (POST /occupancies/{id}/correct): Korrigiert Grund, Beginn, geplantes Ende oder «verfügbar ab» eines falsch erfassten …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_correct

`POST /api/atrion/v1/occupancies/{id}/correct`

Korrigiert Grund, Beginn, geplantes Ende oder «verfügbar ab» eines falsch erfassten Leerstands, mit einer Pflichtnotiz für seinen Verlauf. Die Belegungen bleiben lückenlos.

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
| `available_from` | date oder null |  | Korrigiertes «verfügbar ab»; null entfernt es. |
| `correction_note` | string | ja | Warum die Belegung korrigiert wird. |
| `date_start` | date |  | Korrigierter erster Tag; die vorherige Belegung endet am Vortag. |
| `planned_end` | date oder null |  | Korrigiertes geplantes Ende; null entfernt es. |
| `vacancy_reason` | Wert: Id oder Code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Korrigierter Grund: Id oder Code. |
