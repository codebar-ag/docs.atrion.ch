---
description: "atrion API master_lease_termination_reason_read (GET /master_lease_termination_reasons/{id}): Lit un motif de résiliation d'un bail par son id, avec tous …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_lease_termination_reason_read

`GET /api/atrion/v1/master_lease_termination_reasons/{id}`

Lit un motif de résiliation d'un bail par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_lease_termination_reason.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
