---
description: "atrion API contact_read (GET /contacts/{id}): Lit un contact par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_read

`GET /api/atrion/v1/contacts/{id}`

Lit un contact par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `contact.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
