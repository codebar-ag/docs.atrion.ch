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
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `clerk_user` | Valeur : id ou code |  | Gestionnaire |
| `code` | string |  | Clé courte fixe de l'équipe, p. ex. son numéro dans Rimo (``verwgebiet``). |
| `email` | string |  | E-mail |
| `management_units` | Liste de Valeur : id ou code |  | Les gérances pour lesquelles l'équipe travaille. |
| `members` | Liste de Valeur : id ou code |  | Membres |
| `name` | string |  | Nom |
| `phone` | string |  | Téléphone |
| `responsible_user` | Valeur : id ou code |  | Responsable |
| `sequence` | integer |  | Séquence |
