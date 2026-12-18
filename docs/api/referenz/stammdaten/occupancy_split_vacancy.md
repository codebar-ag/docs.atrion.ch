---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Ändert den Leerstand eines Objekts ab einem Tag: Der Leerstand dieses Tages endet am …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Ändert den Leerstand eines Objekts ab einem Tag: Der Leerstand dieses Tages endet am Vortag, und ein neuer mit dem neuen Grund beginnt. Nur Leerstände; «vermietet» kommt aus einem Mietvertrag, nie von Hand.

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
| `available_from` | date |  | Ab wann das Objekt vermietet werden kann. |
| `date_start` | date | ja | Erster Tag des neuen Leerstands; darf in der Zukunft liegen. |
| `note` | string |  | Notiz zum neuen Leerstand. |
| `planned_end` | date |  | Der neue Leerstand ist bis dann geplant, z. B. Umbau bis 30. Juni. |
| `vacancy_reason` | Wert: Id oder Code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | ja | Grund des neuen Leerstands: Id oder Code, z. B. renovation. |
