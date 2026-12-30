---
description: "atrion API record_tasks (POST /op/record.tasks): Tâches ouvertes et rappels d'atrion avec leur échéance : avec resource et id ceux d'un enregistrement, sans …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_tasks

`POST /api/atrion/v1/op/record.tasks`

Tâches ouvertes et rappels d'atrion avec leur échéance : avec resource et id ceux d'un enregistrement, sans eux les tâches de la personne qui demande. Les échéances des baux sont dans lease.deadlines.

| Propriété | Valeur |
|---|---|
| Outil MCP | `record_tasks` |
| Droit | atrion User |
| Type | lecture |
| Opération | `record.tasks` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_to` | date |  | Seulement les tâches échues ce jour ou avant. |
| `id` | uuid |  | Id de l'enregistrement. |
| `limit` | integer |  | Nombre maximal de tâches, les plus urgentes d'abord. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` |  | Seulement les tâches d'un enregistrement : ce qu'il est, avec id. |
