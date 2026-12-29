---
description: "atrion API property_request_activation (POST /properties/{id}/request_activation): Demande aux administrateurs responsables de ses équipes, sinon à tous, de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_request_activation

`POST /api/atrion/v1/properties/{id}/request_activation`

Demande aux administrateurs responsables de ses équipes, sinon à tous, de vérifier et d'activer un immeuble en brouillon : une tâche pour chacun. Une seule demande ouverte par personne.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_request_activation` |
| Droit | atrion User |
| Type | écriture |
| Opération | `property.request_activation` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
