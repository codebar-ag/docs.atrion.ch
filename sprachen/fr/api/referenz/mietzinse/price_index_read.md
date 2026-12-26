---
description: "atrion API price_index_read (GET /price_indexes/{id}): Lit une valeur de l'indice des prix à la consommation par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_read

`GET /api/atrion/v1/price_indexes/{id}`

Lit une valeur de l'indice des prix à la consommation par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `price_index_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `price_index.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
