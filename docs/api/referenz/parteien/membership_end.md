---
description: "atrion API membership_end (POST /memberships/{id}/end): Beendet eine Mitgliedschaft auf ein Datum mit einem Grund."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Beendet eine Mitgliedschaft auf ein Datum mit einem Grund. Die Mitgliedschaft bleibt im Verlauf.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `membership.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Mitgliedschaft. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) | ja | Warum sie endet: Id oder Code von atrion.master.membership.end.reason. |
