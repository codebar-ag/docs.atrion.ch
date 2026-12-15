---
description: "atrion API team_create (POST /teams): Crée une équipe."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_create

`POST /api/atrion/v1/teams`

Crée une équipe. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_create` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `team.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string |  | Clé courte fixe de l'équipe, p. ex. son numéro dans Rimo (``verwgebiet``). |
| `name` | string | oui | Nom |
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
| `import_date` | date-time |  | Importé le |
