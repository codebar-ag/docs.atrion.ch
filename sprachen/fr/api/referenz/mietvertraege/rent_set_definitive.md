---
description: "atrion API rent_set_definitive (POST /rents/{id}/set_definitive): Rend définitif un loyer provisoire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_set_definitive

`POST /api/atrion/v1/rents/{id}/set_definitive`

Rend définitif un loyer provisoire. Les frais accessoires doivent alors être mentionnés un par un ; ensuite, le loyer ne change qu'avec une note en indiquant la raison (rent.correct).

| Propriété | Valeur |
|---|---|
| Outil MCP | `rent_set_definitive` |
| Droit | atrion User |
| Type | écriture |
| Opération | `rent.set_definitive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
