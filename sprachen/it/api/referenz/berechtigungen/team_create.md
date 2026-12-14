---
description: "atrion API team_create (POST /teams): Creates a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_create

`POST /api/atrion/v1/teams`

Creates a team. With dry_run it only checks and returns all errors.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_create` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `team.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string | sì | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Valore: id o codice |  | Responsible |
| `clerk_user` | Valore: id o codice |  | Clerk |
| `members` | Elenco di Valore: id o codice |  | Members |
| `management_units` | Elenco di Valore: id o codice |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
