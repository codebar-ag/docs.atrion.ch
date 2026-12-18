---
description: "atrion API street_read (GET /streets/{id}): Lit une rue de la Poste par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# street_read

`GET /api/atrion/v1/streets/{id}`

Lit une rue de la Poste par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `street_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `street.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
