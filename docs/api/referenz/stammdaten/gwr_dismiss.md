---
description: "atrion API gwr_dismiss (POST /op/gwr.dismiss): Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_dismiss

`POST /api/atrion/v1/op/gwr.dismiss`

Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_dismiss` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `gwr.dismiss` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `proposal` | uuid | ja | Id of the proposal, from gwr.missing. |
