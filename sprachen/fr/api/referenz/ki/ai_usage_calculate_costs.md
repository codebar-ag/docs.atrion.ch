---
description: "atrion API ai_usage_calculate_costs (POST /op/ai_usage.calculate_costs): Calcule les coûts des appels qui n'en ont pas (cost_state missing) et pour lesquels …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_calculate_costs

`POST /api/atrion/v1/op/ai_usage.calculate_costs`

Calcule les coûts des appels qui n'en ont pas (cost_state missing) et pour lesquels la liste de prix a maintenant un prix. Les coûts existants ne changent jamais. Uniquement un administrateur système.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_usage_calculate_costs` |
| Droit | base.group_system |
| Type | écriture |
| Opération | `ai_usage.calculate_costs` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
