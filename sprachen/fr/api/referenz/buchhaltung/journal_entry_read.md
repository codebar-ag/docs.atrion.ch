---
description: "atrion API journal_entry_read (GET /journal_entries/{id}): Lit une facture ou une écriture par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_read

`GET /api/atrion/v1/journal_entries/{id}`

Lit une facture ou une écriture par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `journal_entry_read` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `journal_entry.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
