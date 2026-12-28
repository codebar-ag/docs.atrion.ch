---
description: "atrion API unit_create_many (POST /op/unit.create_many): Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex. un nouveau bâtiment avec ses …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex. un nouveau bâtiment avec ses appartements et places de parc. Les numéros omis se suivent par immeuble.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_create_many` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit.create_many` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `units` | Liste de object | oui | Jusqu'à 500 objets, chacun comme pour unit.create. |
