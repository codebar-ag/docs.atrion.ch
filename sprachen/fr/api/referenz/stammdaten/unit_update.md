---
description: "atrion API unit_update (PATCH /units/{id}): Changes fields of a unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_update

`PATCH /api/atrion/v1/units/{id}`

Changes fields of a unit. Fields left out stay as they are.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `admin_number` | string |  | Administrative dwelling number (GWR). |
| `ancillary_rooms` | string |  | Ancillary rooms, e.g. cellar 12. |
| `area_m2` | number |  | Lettable area in m². |
| `building` | Valeur : id ou code |  | Building of the unit: its id. Required except for outdoor unit types; when the property has exactly one building, it is taken. |
| `ewid` | integer |  | Federal dwelling id (GWR), 1 to 999, unique in the building; only for unit types with EWID. |
| `floor` | Valeur : id ou code (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Floor: id or code of atrion.master.floor, e.g. og2. |
| `lease_name` | string |  | Name in the lease; default the name. |
| `name` | string |  | Name; proposed from type, rooms, floor and position when left out. |
| `number` | string |  | Unit number, unique in the property, e.g. 101; the next free number when left out. |
| `oto_id` | string |  | Id of the fibre outlet (OTO). |
| `physical_number` | string |  | Physical dwelling number (GWR). |
| `position` | string |  | Position on the floor, e.g. left. |
| `room_height` | number |  | Room height in m. |
| `rooms` | number |  | Rooms in steps of 0.5, e.g. 3.5. |
| `shared_use` | string |  | Shared use, e.g. garden. |
| `type` | Valeur : id ou code (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) |  | Unit type: id or code of atrion.master.unit.type. |
| `usage` | Valeur : id ou code (`residential`, `commercial`, `mixed`) |  | Usage: id or code of atrion.master.unit.usage; default from the unit type. |
| `value_quota` | number |  | Value quota in per mille (condominium). |
