---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corrects dates, share or role of a membership afterwards, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrects dates, share or role of a membership afterwards, with a required note. Only atrion Administrator.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `membership_correct` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `membership.correct` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `date_start` | date |  | Corrected start. |
| `date_end` | date o null |  | Corrected end; null makes it current again. |
| `share` | number o null |  | Corrected share. |
| `role` | Valore: id o codice (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `member`) |  | Corrected role: id or code of atrion.master.membership.role. |
| `end_reason` | Valore: id o codice (`sale`, `death`, `divorce`, `left`, `other`) o null |  | Corrected end reason. |
| `correction_note` | string | sì | Why the data is corrected. |
