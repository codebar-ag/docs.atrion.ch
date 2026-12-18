---
description: "atrion API gwr_missing (POST /op/gwr.missing): La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (lorsque leur …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (lorsque leur type en a un) des immeubles en brouillon ou actifs, chacun avec sa proposition ouverte issue de building.gwr_lookup ou unit.gwr_suggest. Reprendre une proposition avec gwr.take, l'écarter avec gwr.dismiss.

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
| `kind` | string: `egid`, `ewid` |  | Uniquement les bâtiments (egid) ou uniquement les objets (ewid). |
| `limit` | integer |  | Au plus ce nombre d'entrées. |
| `mandate` | uuid |  | Uniquement ce mandat : son id. |
| `offset` | integer |  | Ignorer ce nombre d'entrées. |
