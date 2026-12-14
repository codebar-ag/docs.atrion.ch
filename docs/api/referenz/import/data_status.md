---
description: "atrion API data_status (POST /op/data.status): Sagt, ob atrion live ist (data.go_live erfolgt) und seit wann; vorher lassen sich die Daten zurücksetzen."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_status

`POST /api/atrion/v1/op/data.status`

Sagt, ob atrion live ist (data.go_live erfolgt) und seit wann; vorher lassen sich die Daten zurücksetzen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_status` |
| Recht | atrion User |
| Art | lesend |
| Operation | `data.status` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
