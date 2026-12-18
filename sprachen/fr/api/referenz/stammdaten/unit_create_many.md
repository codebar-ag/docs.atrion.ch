---
description: "atrion API unit_create_many (POST /op/unit.create_many): Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create_many

`POST /api/atrion/v1/op/unit.create_many`

Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex. un nouveau bâtiment avec ses appartements et places de parc. Les numéros omis se suivent par immeuble.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_create_many` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit.create_many` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `units` | Liste de object | oui | Jusqu'à 500 objets, chacun comme pour unit.create. |
