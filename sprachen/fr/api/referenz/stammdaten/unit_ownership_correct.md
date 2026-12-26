---
description: "atrion API unit_ownership_correct (POST /unit_ownerships/{id}/correct): Corrige la part, les dates ou le motif de fin d'une propriété d'objet saisie de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_correct

`POST /api/atrion/v1/unit_ownerships/{id}/correct`

Corrige la part, les dates ou le motif de fin d'une propriété d'objet saisie de façon erronée, avec une note obligatoire. Les règles de chaque jour restent valables. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_ownership_correct` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `unit_ownership.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `share` | number |  | Part corrigée. |
| `date_start` | date |  | Début corrigé. |
| `date_end` | date ou null |  | Fin corrigée ; null la rend de nouveau actuelle. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) ou null |  | Motif de fin corrigé. |
| `correction_note` | string | oui | Pourquoi la correction est faite. |
