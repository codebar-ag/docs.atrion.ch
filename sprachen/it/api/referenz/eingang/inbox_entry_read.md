---
description: "atrion API inbox_entry_read (GET /inbox_entries/{id}): Legge una voce della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_read

`GET /api/atrion/v1/inbox_entries/{id}`

Legge una voce della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_entry_read` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | lettura |
| Operazione | `inbox_entry.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
