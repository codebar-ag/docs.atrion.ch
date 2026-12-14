---
description: "atrion API master_bank_usage_read (GET /master_bank_usages/{id}): Reads one bank account usage by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_bank_usage_read

`GET /api/atrion/v1/master_bank_usages/{id}`

Reads one bank account usage by its id with all fields the API shows.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_bank_usage.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
