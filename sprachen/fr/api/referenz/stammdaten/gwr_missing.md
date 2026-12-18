---
description: "atrion API gwr_missing (POST /op/gwr.missing): The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. Take a proposal with gwr.take, drop it with gwr.dismiss.

| Propriété | Valeur |
|---|---|
| Outil MCP | `gwr_missing` |
| Droit | atrion User |
| Type | lecture |
| Opération | `gwr.missing` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `kind` | string: `egid`, `ewid` |  | Only buildings (egid) or only units (ewid). |
| `limit` | integer |  | At most this many entries. |
| `mandate` | uuid |  | Only this mandate: its id. |
| `offset` | integer |  | Skip this many entries. |
