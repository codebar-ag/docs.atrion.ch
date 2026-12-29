---
description: "atrion API lease_take_over_unit (POST /leases/{id}/take_over_unit): Reprend à nouveau la désignation, les annexes, l'usage commun et la note de l'objet dans …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_take_over_unit

`POST /api/atrion/v1/leases/{id}/take_over_unit`

Reprend à nouveau la désignation, les annexes, l'usage commun et la note de l'objet dans un bail actif, p. ex. après la correction d'un faux numéro de cave sur l'objet. L'activation les reprend une fois.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_take_over_unit` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.take_over_unit` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
