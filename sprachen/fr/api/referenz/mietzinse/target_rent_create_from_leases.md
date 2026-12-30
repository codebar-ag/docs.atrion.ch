---
description: "atrion API target_rent_create_from_leases (POST /op/target_rent.create_from_leases): Reprend les loyers des baux d'aujourd'hui comme loyers théoriques dès …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create_from_leases

`POST /api/atrion/v1/op/target_rent.create_from_leases`

Reprend les loyers des baux d'aujourd'hui comme loyers théoriques dès aujourd'hui, jusqu'à 500 objets en une fois, tous ou aucun. Un objet qui a un loyer théorique pour aujourd'hui ou plus tard le garde, et aucun bail ne change. Un rabais personnel n'est pas repris. Consultez d'abord target_rent.preview_from_leases.

| Propriété | Valeur |
|---|---|
| Outil MCP | `target_rent_create_from_leases` |
| Droit | atrion User |
| Type | écriture |
| Opération | `target_rent.create_from_leases` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `mandate` | uuid |  | Seulement les objets de ce mandat. |
| `property` | uuid |  | Seulement les objets de cet immeuble. |
| `units` | Liste de uuid |  | Seulement ces objets ; sans units, property ni mandate, tous ceux que vous pouvez voir. |
