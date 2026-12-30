---
description: "atrion API record_history (POST /op/record.history): Ce qui a changé sur un enregistrement et quand : chaque champ avec sa valeur avant et après, et des …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_history

`POST /api/atrion/v1/op/record.history`

Ce qui a changé sur un enregistrement et quand : chaque champ avec sa valeur avant et après, et des événements comme une activation. Seulement les champs que la personne peut lire, et jamais qui les a modifiés. Ce qui vaut aujourd'hui se lit dans l'enregistrement lui-même.

| Propriété | Valeur |
|---|---|
| Outil MCP | `record_history` |
| Droit | atrion User |
| Type | lecture |
| Opération | `record.history` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `id` | uuid | oui | Id de l'enregistrement. |
| `limit` | integer |  | Nombre maximal d'entrées, les plus récentes d'abord. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` | oui | Ce qu'est l'enregistrement. |
