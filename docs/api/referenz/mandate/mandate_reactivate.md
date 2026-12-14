---
description: "atrion API mandate_reactivate (POST /mandates/{id}/reactivate): Nimmt eine Kündigung zurück oder macht ein archiviertes Mandat wieder aktiv."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_reactivate

`POST /api/atrion/v1/mandates/{id}/reactivate`

Nimmt eine Kündigung zurück oder macht ein archiviertes Mandat wieder aktiv. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_reactivate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.reactivate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
