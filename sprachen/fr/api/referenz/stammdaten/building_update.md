---
description: "atrion API building_update (PATCH /buildings/{id}): Modifie des champs du bâtiment."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_update

`PATCH /api/atrion/v1/buildings/{id}`

Modifie des champs du bâtiment. Les champs omis restent inchangés.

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
| `city` | string |  | Localité ; si elle est omise, celle de l'immeuble, pour la Suisse la localité officielle. |
| `country` | Valeur : id ou code |  | Pays : id ou code ISO ; s'il est omis, celui de l'immeuble. |
| `egid` | integer |  | Identificateur fédéral de bâtiment (RegBL), 1 à 999 999 999 ; unique. |
| `floors_above` | integer |  | Étages hors sol. |
| `floors_below` | integer |  | Étages en sous-sol. |
| `group` | string |  | Lotissement ou ensemble auquel appartient le bâtiment. |
| `house_number` | string |  | Numéro de maison ; s'il est omis, celui de l'immeuble. |
| `insurance_value` | number |  | Valeur d'assurance du bâtiment dans la monnaie du mandat. |
| `insurance_value_date` | date |  | Jour à partir duquel la valeur d'assurance s'applique. |
| `name` | string |  | Nom du bâtiment ; s'il est omis, « rue numéro ». |
| `property` | Valeur : id ou code |  | Immeuble auquel appartient le bâtiment : son id. Ne change que tant que l'immeuble est en brouillon. |
| `street` | string |  | Rue ; si elle est omise, celle de l'immeuble. |
| `volume_m3` | number |  | Volume en m³ (SIA 416). |
| `year_built` | integer |  | Année de construction. |
| `year_renovated` | integer |  | Année de la dernière rénovation. |
| `zip` | string |  | NPA ; s'il est omis, celui de l'immeuble. |
