---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Proposes the EWID of the units of a building that have a type with EWID and none yet: the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. A pair that is the only best for both with a score of at least 0.9 is taken with apply (and the empty dwelling numbers with it); the others wait on the check list of missing ids. When the GWR cannot be asked, nothing is changed.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_gwr_suggest` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit.gwr_suggest` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `apply` | boolean |  | Take every EWID that matches clearly. |
