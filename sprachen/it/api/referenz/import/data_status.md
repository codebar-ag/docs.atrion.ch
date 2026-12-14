---
description: "atrion API data_status (POST /op/data.status): Tells whether atrion is live (data.go_live done), and since when; before it data can be reset."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_status

`POST /api/atrion/v1/op/data.status`

Tells whether atrion is live (data.go_live done), and since when; before it data can be reset.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `data_status` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `data.status` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
