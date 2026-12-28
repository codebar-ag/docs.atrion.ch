---
description: "atrion API property_end (POST /properties/{id}/end): Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa propriété se terminent le même jour. L'archiver ensuite. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_end` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `property.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour de la gérance de l'immeuble. |
| `reason` | string | oui | Pourquoi cela se termine, p. ex. vente ou démolition. |
