---
description: "atrion API gwr_dismiss (POST /op/gwr.dismiss): Écarte une proposition RegBL de la liste de contrôle qui ne convient pas ; le bâtiment ou l'objet reste sur …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_dismiss

`POST /api/atrion/v1/op/gwr.dismiss`

Écarte une proposition RegBL de la liste de contrôle qui ne convient pas ; le bâtiment ou l'objet reste sur la liste sans proposition jusqu'à une nouvelle recherche.

| Propriété | Valeur |
|---|---|
| Outil MCP | `gwr_dismiss` |
| Droit | atrion User |
| Type | écriture |
| Opération | `gwr.dismiss` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `proposal` | uuid | oui | Id de la proposition, issu de gwr.missing. |
