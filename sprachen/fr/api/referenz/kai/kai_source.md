---
description: "atrion API kai_source (POST /op/kai.source): Montre une source de Kai : son origine, sa date, ce qui a changé dans la loi depuis et de courtes citations de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_source

`POST /api/atrion/v1/op/kai.source`

Montre une source de Kai : son origine, sa date, ce qui a changé dans la loi depuis et de courtes citations de ses passages. Le texte entier se trouve dans l'original.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_source` |
| Droit | atrion_kai.group_kai |
| Type | lecture |
| Opération | `kai.source` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `id` | integer | oui | Numéro de la source. |
| `text` | string |  | Uniquement les passages contenant ces mots. |
