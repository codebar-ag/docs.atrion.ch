---
description: "atrion API ai_price_delete_mistake (POST /ai_prices/{id}/delete_mistake): Supprime définitivement un prix saisi par erreur : seulement tant qu'aucun appel …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_delete_mistake

`POST /api/atrion/v1/ai_prices/{id}/delete_mistake`

Supprime définitivement un prix saisi par erreur : seulement tant qu'aucun appel n'a été calculé avec lui. Un prix utilisé s'archive dans son formulaire. Uniquement un administrateur système.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_price_delete_mistake` |
| Droit | base.group_system |
| Type | écriture |
| Opération | `ai_price.delete_mistake` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |
