---
description: "atrion API address_archive (POST /addresses/{id}/archive): Archiviert eine Adresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_archive

`POST /api/atrion/v1/addresses/{id}/archive`

Archiviert eine Adresse. Der Datensatz bleibt gespeichert und lässt sich wiederherstellen; nichts wird gelöscht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_archive` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
