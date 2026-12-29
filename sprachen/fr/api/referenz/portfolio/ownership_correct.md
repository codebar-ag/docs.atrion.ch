---
description: "atrion API ownership_correct (POST /ownerships/{id}/correct): Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_correct

`POST /api/atrion/v1/ownerships/{id}/correct`

Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, avec une note obligatoire. Les règles de chaque jour restent valables.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ownership_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `ownership.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `correction_note` | string | oui | Pourquoi la correction est faite. |
| `date_end` | date ou null |  | Fin corrigée ; null la rend de nouveau actuelle. |
| `date_start` | date |  | Début corrigé. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) ou null |  | Motif de fin corrigé. |
| `is_lessor` | boolean |  | Bailleur corrigé. |
| `share` | object |  | Part corrigée sous forme de fraction. |
| `share.denominator` | integer | oui | Nombre du bas, p. ex. 3. |
| `share.numerator` | integer | oui | Nombre du haut, p. ex. 1. |
