---
description: "atrion API ai_provider_check (POST /ai_providers/{id}/check): Demande au fournisseur d'IA ses modèles (GET <url>/models) et enregistre statut, heure et modèles."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_check

`POST /api/atrion/v1/ai_providers/{id}/check`

Demande au fournisseur d'IA ses modèles (GET <url>/models) et enregistre statut, heure et modèles. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_provider_check` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_provider.check` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
