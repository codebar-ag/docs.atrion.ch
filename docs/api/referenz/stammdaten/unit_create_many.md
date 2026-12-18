---
description: "atrion API unit_create_many (POST /op/unit.create_many): Legt bis zu 500 Objekte auf einmal an, alle oder keines, z. B."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Legt bis zu 500 Objekte auf einmal an, alle oder keines, z. B. ein neues Gebäude mit seinen Wohnungen und Parkplätzen. Fehlende Nummern laufen je Liegenschaft weiter.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_create_many` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit.create_many` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `units` | Liste von object | ja | Bis zu 500 Objekte, je wie bei unit.create. |
