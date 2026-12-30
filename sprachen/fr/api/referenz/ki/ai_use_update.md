---
description: "atrion API ai_use_update (PATCH /ai_uses/{id}): Modifie des champs de l'utilisation de l'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_update

`PATCH /api/atrion/v1/ai_uses/{id}`

Modifie des champs de l'utilisation de l'IA. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_use.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `active` | boolean |  | Activée |
| `daily_limit` | integer |  | Combien de fois par jour au maximum atrion interroge le fournisseur, pour les clients (ai.ask) et pour lui-même. Un jour est un jour en Suisse. |
| `daily_pages` | integer |  | Après ce nombre de pages lues par un fournisseur, atrion n'en envoie plus ce jour-là ; 0 : pas de limite. |
| `daily_tokens` | integer |  | Après ce nombre de tokens de questions et de réponses, atrion n'interroge plus ce jour-là ; 0 : pas de limite. |
| `model` | string |  | Modèle propre à l'utilisation ; vide : le modèle du fournisseur. |
| `provider` | Valeur : id ou code |  | Fournisseur |
| `sequence` | integer |  | Place dans la liste des utilisations. |
