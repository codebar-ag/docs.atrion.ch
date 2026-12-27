---
description: "atrion API inbox_rule_read (GET /inbox_rules/{id}): Legge una regola della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_read

`GET /api/atrion/v1/inbox_rules/{id}`

Legge una regola della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `inbox_rule_read` |
| Diritto | atrion_inbox.group_inbox |
| Tipo | lettura |
| Operazione | `inbox_rule.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
