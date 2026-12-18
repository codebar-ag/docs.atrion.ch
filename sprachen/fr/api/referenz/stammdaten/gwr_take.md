---
description: "atrion API gwr_take (POST /op/gwr.take): Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. Without choice the best candidate is taken.

| Propriété | Valeur |
|---|---|
| Outil MCP | `gwr_take` |
| Droit | atrion User |
| Type | écriture |
| Opération | `gwr.take` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `choice` | integer |  | The EGID or EWID to take among the candidates; default the best one. |
| `proposal` | uuid | oui | Id of the proposal, from gwr.missing. |
