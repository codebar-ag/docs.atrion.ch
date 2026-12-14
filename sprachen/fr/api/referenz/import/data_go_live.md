---
description: "atrion API data_go_live (POST /op/data.go_live): Termine la reprise des anciennes données : une seule fois et de manière irréversible."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_go_live

`POST /api/atrion/v1/op/data.go_live`

Termine la reprise des anciennes données : une seule fois et de manière irréversible. Ensuite, data.reset et import_run.revert refusent. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `data_go_live` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `data.go_live` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `database` | string | oui | Nom de la base de données, pour confirmer qu'il s'agit du bon atrion. |
