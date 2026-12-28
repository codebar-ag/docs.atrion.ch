---
description: "atrion API payment_read (GET /payments/{id}): Legge un pagamento tramite il suo id, con tutti i campi mostrati dall'API."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_read

`GET /api/atrion/v1/payments/{id}`

Legge un pagamento tramite il suo id, con tutti i campi mostrati dall'API.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `payment_read` |
| Diritto | account.group_account_invoice |
| Tipo | lettura |
| Operazione | `payment.read` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
