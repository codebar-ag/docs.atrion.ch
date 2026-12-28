---
description: "atrion API ai_model_create (POST /ai_models): Crée un modèle d'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_create

`POST /api/atrion/v1/ai_models`

Crée un modèle d'IA. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_model_create` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_model.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `category` | string: `chat`, `embedding`, `speech`, `transcription`, `image`, `ocr`, `other` |  | À quoi sert le modèle ; déduit de son nom, sauf si quelqu'un le corrige. |
| `name` | string | oui | Nom du modèle chez le fournisseur ; chez Azure Foundry, celui du déploiement. |
| `provider` | Valeur : id ou code | oui | Fournisseur |
| `reasoning` | string: `yes`, `no` |  | Si le modèle accepte un effort de raisonnement ; null : déduit du nom. |
| `token_parameter` | string: `max_tokens`, `max_completion_tokens` |  | Comment l'interface nomme la limite de la réponse ; null : déduit du nom. |
| `web_search` | string: `yes`, `no` |  | Si le modèle cherche sur internet ; null : déduit du nom. |
