---
description: "atrion API unit_create_many (POST /op/unit.create_many): Creates up to 500 units in one go, all or none, e.g."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Creates up to 500 units in one go, all or none, e.g. a new building with its apartments and parking spaces. Numbers left out continue per property.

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
| `units` | Liste von object | ja | Up to 500 units, each as for unit.create. |
