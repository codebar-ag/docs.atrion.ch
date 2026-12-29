---
description: "atrion API payment_read (GET /payments/{id}): Liest eine Zahlung über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_read

`GET /api/atrion/v1/payments/{id}`

Liest eine Zahlung über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `payment_read` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `payment.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
