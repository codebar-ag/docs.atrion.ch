---
description: "atrion API rent_read (GET /rents/{id}): Lit un loyer par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_read

`GET /api/atrion/v1/rents/{id}`

Lit un loyer par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `rent_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `rent.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
