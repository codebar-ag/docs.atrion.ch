---
description: "atrion API inbox_entry_read (GET /inbox_entries/{id}): Lit une entrée de l'application Entrée par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_read

`GET /api/atrion/v1/inbox_entries/{id}`

Lit une entrée de l'application Entrée par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_read` |
| Droit | atrion_inbox.group_inbox |
| Type | lecture |
| Opération | `inbox_entry.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
