---
description: "atrion API property_vat_share (POST /properties/{id}/vat_share): Part soumise à l'option d'un immeuble à une date de référence pour l'impôt préalable, selon …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_vat_share

`POST /api/atrion/v1/properties/{id}/vat_share`

Part soumise à l'option d'un immeuble à une date de référence pour l'impôt préalable, selon la surface et selon le loyer net. Les baux en cours ce jour-là sont comptés ; les objets vacants n'y figurent pas. La comptabilité décide laquelle des deux parts s'applique.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_vat_share` |
| Droit | atrion User |
| Type | lecture |
| Opération | `property.vat_share` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `at` | date |  | Date de référence ; par défaut aujourd'hui. |
