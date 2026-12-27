---
description: "atrion API lease_termination_read (GET /lease_terminations/{id}): Lit une résiliation d'un bail par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_read

`GET /api/atrion/v1/lease_terminations/{id}`

Lit une résiliation d'un bail par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_termination_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_termination.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
