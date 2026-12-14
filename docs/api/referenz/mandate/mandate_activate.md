---
description: "atrion API mandate_activate (POST /mandates/{id}/activate): Aktiviert ein Mandat im Entwurf, nachdem seine Grunddaten (Name, Adresse, Beginn) geprüft sind."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Aktiviert ein Mandat im Entwurf, nachdem seine Grunddaten (Name, Adresse, Beginn) geprüft sind. Gibt alle fehlenden Angaben auf einmal zurück. Nur atrion Administrator und der Import.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_activate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.activate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
