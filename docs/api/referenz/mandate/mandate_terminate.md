---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Terminates an active mandate: it stays active until date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Terminates an active mandate: it stays active until date_end. Only atrion Administrator and the import.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_terminate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.terminate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `termination_date` | date | ja | Day the termination was given. |
| `date_end` | date | ja | Last day of the management. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | ja | Why the mandate ends: id or code; unknown for imported legacy data. |
