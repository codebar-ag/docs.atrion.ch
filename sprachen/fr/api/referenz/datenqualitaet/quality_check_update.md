---
description: "atrion API quality_check_update (PATCH /quality_checks/{id}): Modifie des champs du contrôle des données."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_update

`PATCH /api/atrion/v1/quality_checks/{id}`

Modifie des champs du contrôle des données. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_check_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `quality_check.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `batch_size` | integer |  | Enregistrements contrôlés avant que les constats soient enregistrés, de 1 à 1000 ; pour les contrôles qui interrogent un registre en ligne. |
| `enabled` | boolean |  | True : il s'exécute en arrière-plan à son intervalle. |
| `interval` | string: `daily`, `weekly`, `monthly` |  | Intervalle |
| `name` | string |  | Nom |
| `purpose` | string |  | Ce que le contrôle recherche. |
