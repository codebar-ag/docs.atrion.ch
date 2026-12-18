---
description: "atrion API unit_archive (POST /units/{id}/archive): Hebt ein Objekt ab einem Tag mit einem Grund auf und archiviert es: Seine Belegung endet am Vortag, und …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Hebt ein Objekt ab einem Tag mit einem Grund auf und archiviert es: Seine Belegung endet am Vortag, und sein Status ist aufgehoben. Nichts wird gelöscht. Nur atrion Administrator.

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
| `date` | date |  | Erster Tag, an dem das Objekt nicht mehr besteht, heute oder früher; Standard heute. Seine Belegung endet am Vortag. |
| `reason` | string | ja | Warum, z. B. mit 12/102 zusammengelegt. |
