---
description: "atrion API privacy_request_read (GET /privacy_requests/{id}): Lit une demande de protection des données par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_read

`GET /api/atrion/v1/privacy_requests/{id}`

Lit une demande de protection des données par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_read` |
| Droit | atrion_privacy.group_person_export |
| Type | lecture |
| Opération | `privacy_request.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
