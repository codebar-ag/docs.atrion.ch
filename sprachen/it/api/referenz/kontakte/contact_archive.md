---
description: "atrion API contact_archive (POST /contacts/{id}/archive): Archives a contact."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_archive

`POST /api/atrion/v1/contacts/{id}/archive`

Archives a contact. It stays stored and can be restored; nothing is deleted.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_archive` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `contact.archive` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id of the record. |
| `Idempotency-Key` | intestazione |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | intestazione |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
