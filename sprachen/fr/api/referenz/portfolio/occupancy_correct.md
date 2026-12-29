---
description: "atrion API occupancy_correct (POST /occupancies/{id}/correct): Corrige le motif, le début, la fin prévue ou « disponible dès » d'une vacance saisie par …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_correct

`POST /api/atrion/v1/occupancies/{id}/correct`

Corrige le motif, le début, la fin prévue ou « disponible dès » d'une vacance saisie par erreur, avec une note obligatoire pour son historique. Les occupations restent sans interruption.

| Propriété | Valeur |
|---|---|
| Outil MCP | `occupancy_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `occupancy.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `available_from` | date ou null |  | « Disponible dès » corrigé ; null le supprime. |
| `correction_note` | string | oui | Pourquoi l'occupation est corrigée. |
| `date_start` | date |  | Premier jour corrigé ; l'occupation précédente se termine la veille. |
| `planned_end` | date ou null |  | Fin prévue corrigée ; null la supprime. |
| `vacancy_reason` | Valeur : id ou code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Motif corrigé : id ou code. |
