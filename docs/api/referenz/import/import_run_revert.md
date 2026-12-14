---
description: "atrion API import_run_revert (POST /import_runs/{id}/revert): Löscht die Datensätze, die ein Importlauf angelegt hat (Mitgliedschaften, Mandate mit ihrer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_revert

`POST /api/atrion/v1/import_runs/{id}/revert`

Löscht die Datensätze, die ein Importlauf angelegt hat (Mitgliedschaften, Mandate mit ihrer Firma, Parteien, Einstellungen, Kommunikationen, Bankkonten, Adressen, Kontakte), in umgekehrter Ladereihenfolge. Datensätze, die der Lauf nur geändert hat, bleiben. Nur vor dem Go-live; nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_revert` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `import_run.revert` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
