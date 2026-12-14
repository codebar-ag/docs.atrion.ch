---
description: "atrion API management_unit_archive (POST /management_units/{id}/archive): Archives a management unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_archive

`POST /api/atrion/v1/management_units/{id}/archive`

Archives a management unit. It stays stored and can be restored; nothing is deleted.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `management_unit_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `management_unit.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
