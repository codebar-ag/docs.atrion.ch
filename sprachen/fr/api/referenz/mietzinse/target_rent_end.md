---
description: "atrion API target_rent_end (POST /target_rents/{id}/end): Termine un loyer théorique sans en créer un nouveau, p. ex. quand le propriétaire utilise lui-même …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_end

`POST /api/atrion/v1/target_rents/{id}/end`

Termine un loyer théorique sans en créer un nouveau, p. ex. quand le propriétaire utilise lui-même l'objet. Un nouveau loyer théorique termine de lui-même celui qui est ouvert (target_rent.create).

| Propriété | Valeur |
|---|---|
| Outil MCP | `target_rent_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `target_rent.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour du loyer théorique. |
