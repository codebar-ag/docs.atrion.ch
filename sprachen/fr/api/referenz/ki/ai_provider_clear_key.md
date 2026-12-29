---
description: "atrion API ai_provider_clear_key (POST /ai_providers/{id}/clear_key): Supprime la clé d'un fournisseur d'IA ; les utilisations qui en ont besoin ne sont …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_clear_key

`POST /api/atrion/v1/ai_providers/{id}/clear_key`

Supprime la clé d'un fournisseur d'IA ; les utilisations qui en ont besoin ne sont plus prêtes. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_provider_clear_key` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_provider.clear_key` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
