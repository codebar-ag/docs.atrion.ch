---
description: "atrion API ai_provider_use_for_fitting (POST /ai_providers/{id}/use_for_fitting): Choisit le fournisseur d'IA pour chaque utilisation sans fournisseur qu'il …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_use_for_fitting

`POST /api/atrion/v1/ai_providers/{id}/use_for_fitting`

Choisit le fournisseur d'IA pour chaque utilisation sans fournisseur qu'il peut servir. Une utilisation dans laquelle atrion interroge de lui-même est laissée de côté : son fournisseur se choisit avec ai_use.update. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_provider_use_for_fitting` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_provider.use_for_fitting` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
