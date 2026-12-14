---
description: "atrion API team_update (PATCH /teams/{id}): Changes fields of a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Changes fields of a team. Fields left out stay as they are.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_update` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `team.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Valore: id o codice |  | Responsible |
| `clerk_user` | Valore: id o codice |  | Clerk |
| `members` | Elenco di Valore: id o codice |  | Members |
| `management_units` | Elenco di Valore: id o codice |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
