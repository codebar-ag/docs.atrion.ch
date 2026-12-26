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
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `property` | Valeur : id ou code |  | Immeuble auquel appartient le bâtiment : son id. Ne change que tant que l'immeuble est en brouillon. |
| `name` | string |  | Nom du bâtiment ; s'il est omis, « rue numéro ». |
| `street` | string |  | Rue ; si elle est omise, celle de l'immeuble. |
| `house_number` | string |  | Numéro de maison ; s'il est omis, celui de l'immeuble. |
| `house_number_suffix` | string |  | Complément du numéro, p. ex. a dans 12a ; s'il est omis, celui de l'immeuble. |
| `zip` | string |  | NPA ; s'il est omis, celui de l'immeuble. |
| `city` | string |  | Localité ; si elle est omise, celle de l'immeuble, pour la Suisse la localité officielle. |
| `country` | Valeur : id ou code |  | Pays : id ou code ISO ; s'il est omis, celui de l'immeuble. |
| `egid` | integer |  | Identificateur fédéral de bâtiment (RegBL), 1 à 999 999 999 ; unique. |
| `group` | string |  | Lotissement ou ensemble auquel appartient le bâtiment. |
| `year_built` | integer |  | Année de construction. |
| `year_renovated` | integer |  | Année de la dernière rénovation. |
| `floors_above` | integer |  | Étages hors sol. |
| `floors_below` | integer |  | Étages en sous-sol. |
| `insurance_value` | number |  | Valeur d'assurance du bâtiment dans la monnaie du mandat. |
| `insurance_value_date` | date |  | Jour à partir duquel la valeur d'assurance s'applique. |
| `volume_m3` | number |  | Volume en m³ (SIA 416). |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
