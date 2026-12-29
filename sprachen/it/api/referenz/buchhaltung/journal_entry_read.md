---
description: "atrion API journal_entry_read (GET /journal_entries/{id}): Legge una fattura o una registrazione tramite il suo id, con tutti i campi mostrati dall'API."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_read

`GET /api/atrion/v1/journal_entries/{id}`

Legge una fattura o una registrazione tramite il suo id, con tutti i campi mostrati dall'API.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `journal_entry_read` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `journal_entry.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
