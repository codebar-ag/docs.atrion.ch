---
description: "atrion API bank_read (GET /banks/{id}): Lit une banque du répertoire des banques par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_read

`GET /api/atrion/v1/banks/{id}`

Lit une banque du répertoire des banques par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `bank_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `bank.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
