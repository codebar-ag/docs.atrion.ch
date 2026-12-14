---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Terminates an active mandate: it stays active until date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Terminates an active mandate: it stays active until date_end. Only atrion Administrator and the import.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_terminate` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `mandate.terminate` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `termination_date` | date | sì | Day the termination was given. |
| `date_end` | date | sì | Last day of the management. |
| `termination_reason` | Valore: id o codice (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | sì | Why the mandate ends: id or code; unknown for imported legacy data. |
