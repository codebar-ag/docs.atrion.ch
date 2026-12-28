---
description: "atrion API ai_provider_set_key (POST /ai_providers/{id}/set_key): Définit ou remplace la clé d'un fournisseur d'IA et vérifie aussitôt le fournisseur."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_set_key

`POST /api/atrion/v1/ai_providers/{id}/set_key`

Définit ou remplace la clé d'un fournisseur d'IA et vérifie aussitôt le fournisseur. La clé est enregistrée chiffrée et n'est plus jamais affichée. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_provider_set_key` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_provider.set_key` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `api_key` | string | oui | Clé du fournisseur ; enregistrée chiffrée, plus jamais affichée. |
