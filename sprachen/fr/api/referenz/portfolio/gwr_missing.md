---
description: "atrion API gwr_missing (POST /op/gwr.missing): La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (lorsque leur …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (si leur type en a un) des immeubles en brouillon ou actifs, chacun avec sa proposition ouverte de building.gwr_lookup ou unit.gwr_suggest. gwr.take reprend une proposition, quality_finding.ignore l'écarte.

| Propriété | Valeur |
|---|---|
| Outil MCP | `gwr_missing` |
| Droit | atrion User |
| Type | lecture |
| Opération | `gwr.missing` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `cursor` | string |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `kind` | string: `egid`, `ewid` |  | Uniquement les bâtiments (egid) ou uniquement les objets (ewid). |
| `limit` | integer |  | Entrées par page, 200 au maximum. |
| `mandate` | uuid |  | Uniquement ce mandat : son id. |
