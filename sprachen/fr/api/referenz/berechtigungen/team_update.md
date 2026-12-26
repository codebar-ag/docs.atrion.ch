---
description: "atrion API team_update (PATCH /teams/{id}): Modifie des champs de l'équipe."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Modifie des champs de l'équipe. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `team.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string |  | Clé courte fixe de l'équipe, p. ex. son numéro dans Rimo (``verwgebiet``). |
| `name` | string |  | Nom |
| `sequence` | integer |  | Séquence |
| `responsible_user` | Valeur : id ou code |  | Responsable |
| `clerk_user` | Valeur : id ou code |  | Gestionnaire |
| `members` | Liste de Valeur : id ou code |  | Membres |
| `management_units` | Liste de Valeur : id ou code |  | Les gérances pour lesquelles l'équipe travaille. |
| `phone` | string |  | Téléphone |
| `email` | string |  | E-mail |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
