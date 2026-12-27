---
description: "atrion API lease_deposit_read (GET /lease_deposits/{id}): Lit une garantie de loyer par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_read

`GET /api/atrion/v1/lease_deposits/{id}`

Lit une garantie de loyer par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deposit_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_deposit.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
