---
description: "atrion API data_status (POST /op/data.status): Indique si atrion est en service (data.go_live effectué) et depuis quand ; avant, les données peuvent être …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_status

`POST /api/atrion/v1/op/data.status`

Indique si atrion est en service (data.go_live effectué) et depuis quand ; avant, les données peuvent être réinitialisées.

| Propriété | Valeur |
|---|---|
| Outil MCP | `data_status` |
| Droit | atrion User |
| Type | lecture |
| Opération | `data.status` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
