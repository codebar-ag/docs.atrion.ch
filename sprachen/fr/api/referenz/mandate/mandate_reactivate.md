---
description: "atrion API mandate_reactivate (POST /mandates/{id}/reactivate): Annule une résiliation, ou rend de nouveau actif un mandat archivé."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_reactivate

`POST /api/atrion/v1/mandates/{id}/reactivate`

Annule une résiliation, ou rend de nouveau actif un mandat archivé. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_reactivate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `mandate.reactivate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
