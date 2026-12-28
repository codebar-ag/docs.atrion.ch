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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `choice` | integer |  | L'EGID ou l'EWID à reprendre parmi les candidats ; par défaut le meilleur. |
| `proposal` | uuid | oui | Id de la proposition, issu de gwr.missing. |
