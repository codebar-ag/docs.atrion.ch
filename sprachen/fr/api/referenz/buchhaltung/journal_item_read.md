---
description: "atrion API journal_item_read (GET /journal_items/{id}): Lit une ligne d'écriture par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_read

`GET /api/atrion/v1/journal_items/{id}`

Lit une ligne d'écriture par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `journal_item_read` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `journal_item.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
