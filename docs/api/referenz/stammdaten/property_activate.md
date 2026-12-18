---
description: "atrion API property_activate (POST /properties/{id}/activate): Activates a property in draft: its mandate is active and its address complete."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_activate

`POST /api/atrion/v1/properties/{id}/activate`

Activates a property in draft: its mandate is active and its address complete. Returns all missing data at once. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_activate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `property.activate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
