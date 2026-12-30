---
description: "atrion API target_rent_preview_from_leases (POST /op/target_rent.preview_from_leases): Montre quels loyers théoriques target_rent.create_from_leases …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_preview_from_leases

`POST /api/atrion/v1/op/target_rent.preview_from_leases`

Montre quels loyers théoriques target_rent.create_from_leases créerait, et quels objets il laisse tels quels et pourquoi. N'enregistre rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `target_rent_preview_from_leases` |
| Droit | atrion User |
| Type | lecture |
| Opération | `target_rent.preview_from_leases` version 1 |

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
