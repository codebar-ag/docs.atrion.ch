---
description: "atrion API data_go_live (POST /op/data.go_live): Schliesst die Übernahme der Altdaten ab: einmal und unumkehrbar."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_go_live

`POST /api/atrion/v1/op/data.go_live`

Schliesst die Übernahme der Altdaten ab: einmal und unumkehrbar. Danach lehnen data.reset und import_run.revert ab. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_go_live` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `data.go_live` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `database` | string | ja | Name der Datenbank, als Bestätigung, dass das richtige atrion gemeint ist. |
