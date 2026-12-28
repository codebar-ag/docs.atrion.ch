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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `clerk_user` | Valeur : id ou code |  | Gestionnaire |
| `code` | string |  | Clé courte fixe de l'équipe, p. ex. son numéro dans Rimo (``verwgebiet``). |
| `email` | string |  | E-mail |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `management_units` | Liste de Valeur : id ou code |  | Les gérances pour lesquelles l'équipe travaille. |
| `members` | Liste de Valeur : id ou code |  | Membres |
| `name` | string |  | Nom |
| `phone` | string |  | Téléphone |
| `responsible_user` | Valeur : id ou code |  | Responsable |
| `sequence` | integer |  | Séquence |
