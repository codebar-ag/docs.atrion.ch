---
description: "atrion API lease_form_duty_read (GET /lease_form_duties/{id}): Lit un territoire où la formule de loyer initial est obligatoire par son id, avec tous les …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_read

`GET /api/atrion/v1/lease_form_duties/{id}`

Lit un territoire où la formule de loyer initial est obligatoire par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_form_duty_read` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_form_duty.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
