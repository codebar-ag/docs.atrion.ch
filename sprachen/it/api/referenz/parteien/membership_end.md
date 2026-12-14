---
description: "atrion API membership_end (POST /memberships/{id}/end): Ends a membership on a date with a reason."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Ends a membership on a date with a reason. The membership stays in the history.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_end` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `membership.end` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_end` | date | sì | Last day of the membership. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) | sì | Why it ends: id or code of atrion.master.membership.end.reason. |
