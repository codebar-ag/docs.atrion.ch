---
description: "atrion API building_update (PATCH /buildings/{id}): Changes fields of a building."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_update

`PATCH /api/atrion/v1/buildings/{id}`

Changes fields of a building. Fields left out stay as they are.

| Propriété | Valeur |
|---|---|
| Outil MCP | `building_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `building.update` version 1 |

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
| `city` | string |  | Place; from the property when left out, for Switzerland the official locality. |
| `country` | Valeur : id ou code |  | Country: id or ISO code; from the property when left out. |
| `egid` | integer |  | Federal building id (GWR), 1 to 999 999 999; unique. |
| `floors_above` | integer |  | Floors above ground. |
| `floors_below` | integer |  | Floors below ground. |
| `group` | string |  | Estate or block the building belongs to. |
| `house_number` | string |  | House number; from the property when left out. |
| `insurance_value` | number |  | Building insurance value in the currency of the mandate. |
| `insurance_value_date` | date |  | Day the insurance value applies from. |
| `name` | string |  | Name of the building; «street number» when left out. |
| `property` | Valeur : id ou code |  | Property the building belongs to: its id. Moves only while the property is in draft. |
| `street` | string |  | Street; from the property when left out. |
| `volume_m3` | number |  | Volume in m³ (SIA 416). |
| `year_built` | integer |  | Year built. |
| `year_renovated` | integer |  | Year of the last renovation. |
| `zip` | string |  | Postcode; from the property when left out. |
