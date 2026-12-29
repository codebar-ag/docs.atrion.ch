---
description: "atrion API payment_read (GET /payments/{id}): Lit un paiement par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_read

`GET /api/atrion/v1/payments/{id}`

Lit un paiement par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `payment_read` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `payment.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
