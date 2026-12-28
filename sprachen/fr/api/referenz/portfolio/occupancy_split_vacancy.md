---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Modifie la vacance d'un objet à partir d'un jour : la vacance de ce jour se termine la …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Modifie la vacance d'un objet à partir d'un jour : la vacance de ce jour se termine la veille et une nouvelle commence avec le nouveau motif. Uniquement des vacances ; « loué » vient d'un bail, jamais à la main.

| Propriété | Valeur |
|---|---|
| Outil MCP | `occupancy_split_vacancy` |
| Droit | atrion User |
| Type | écriture |
| Opération | `occupancy.split_vacancy` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `available_from` | date |  | Date à partir de laquelle l'objet peut être loué. |
| `date_start` | date | oui | Premier jour de la nouvelle vacance ; peut se situer dans le futur. |
| `note` | string |  | Note sur la nouvelle vacance. |
| `planned_end` | date |  | La nouvelle vacance est prévue jusque-là, p. ex. rénovation jusqu'au 30 juin. |
| `vacancy_reason` | Valeur : id ou code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | oui | Motif de la nouvelle vacance : id ou code, p. ex. renovation. |
