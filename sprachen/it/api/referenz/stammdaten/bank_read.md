---
description: "atrion API bank_read (GET /banks/{id}): Legge una banca dell'anagrafica bancaria tramite il suo id, con tutti i campi che l'API mostra."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_read

`GET /api/atrion/v1/banks/{id}`

Legge una banca dell'anagrafica bancaria tramite il suo id, con tutti i campi che l'API mostra.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `bank_read` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `bank.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
