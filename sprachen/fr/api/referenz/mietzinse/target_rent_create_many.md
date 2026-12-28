---
description: "atrion API target_rent_create_many (POST /op/target_rent.create_many): Crée jusqu'à 500 loyers théoriques en une fois, tous ou aucun, p. ex. ceux d'un …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create_many

`POST /api/atrion/v1/op/target_rent.create_many`

Crée jusqu'à 500 loyers théoriques en une fois, tous ou aucun, p. ex. ceux d'un immeuble ou d'une reprise d'un autre système. Chaque erreur nomme l'objet et le champ, p. ex. rents[3].components[0].amount ; dry_run vérifie seulement et renvoie toutes les erreurs. Depuis Rimo : nettoneu est la composante net, nkneu advance_ancillary ; avec onlybtoneu, btoneu est net.

| Propriété | Valeur |
|---|---|
| Outil MCP | `target_rent_create_many` |
| Droit | atrion User |
| Type | écriture |
| Opération | `target_rent.create_many` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `rents` | Liste de object | oui | Jusqu'à 500 loyers théoriques, chacun comme pour target_rent.create. |
