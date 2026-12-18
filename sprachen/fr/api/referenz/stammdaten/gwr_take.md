---
description: "atrion API gwr_take (POST /op/gwr.take): Reprend une proposition RegBL de la liste de contrôle : pour un bâtiment l'EGID, l'année de construction et les …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_take

`POST /api/atrion/v1/op/gwr.take`

Reprend une proposition RegBL de la liste de contrôle : pour un bâtiment l'EGID, l'année de construction et les étages comme building.gwr_lookup, pour un objet l'EWID et ses numéros de logement vides comme unit.gwr_suggest. Sans choice, le meilleur candidat est repris.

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
| `choice` | integer |  | L'EGID ou l'EWID à reprendre parmi les candidats ; par défaut le meilleur. |
| `proposal` | uuid | oui | Id de la proposition, issu de gwr.missing. |
