---
description: "atrion API journal_item_read (GET /journal_items/{id}): Legge una riga di registrazione tramite il suo id, con tutti i campi mostrati dall'API."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_read

`GET /api/atrion/v1/journal_items/{id}`

Legge una riga di registrazione tramite il suo id, con tutti i campi mostrati dall'API.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `journal_item_read` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `journal_item.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
