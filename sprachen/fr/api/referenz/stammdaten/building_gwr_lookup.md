---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. With apply, one building found (or the egid chosen) gives EGID, year built and floors; otherwise the result waits on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Propriété | Valeur |
|---|---|
| Outil MCP | `building_gwr_lookup` |
| Droit | atrion User |
| Type | écriture |
| Opération | `building.gwr_lookup` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `apply` | boolean |  | Take EGID, year built and floors when exactly one building is found or egid is given. |
| `egid` | integer |  | Look up this EGID instead of the building's own EGID or address, e.g. one of several found. |
