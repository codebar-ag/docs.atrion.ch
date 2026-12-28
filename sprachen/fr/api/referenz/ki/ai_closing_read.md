---
description: "atrion API ai_closing_read (GET /ai_closings/{id}): Lit un justificatif mensuel de l'utilisation de l'IA par son id, avec tous les champs que l'API affiche."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_read

`GET /api/atrion/v1/ai_closings/{id}`

Lit un justificatif mensuel de l'utilisation de l'IA par son id, avec tous les champs que l'API affiche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_closing_read` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `ai_closing.read` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
