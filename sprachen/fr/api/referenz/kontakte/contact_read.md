---
description: "atrion API contact_read (GET /contacts/{id}): Reads one contact by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_read

`GET /api/atrion/v1/contacts/{id}`

Reads one contact by its id with all fields the API shows.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `contact.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
