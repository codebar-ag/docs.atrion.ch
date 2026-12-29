---
description: "atrion API inbox_rule_update (PATCH /inbox_rules/{id}): Modifie des champs de la règle de l'application Entrée."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_update

`PATCH /api/atrion/v1/inbox_rules/{id}`

Modifie des champs de la règle de l'application Entrée. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_rule_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `inbox_rule.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `filing` | string: `check`, `auto` |  | check : une personne classe toujours ; auto : atrion classe lui-même si tout est sans équivoque. |
| `task` | string |  | Ce qu'il faut faire ensuite. |
| `task_user` | Valeur : id ou code |  | Qui reçoit une tâche à chaque document classé. |
