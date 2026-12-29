---
description: "atrion API building_create (POST /buildings): Crée un bâtiment."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_create

`POST /api/atrion/v1/buildings`

Crée un bâtiment. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `building_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `building.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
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
| `house_number_suffix` | string |  | Complément du numéro, p. ex. a dans 12a ; s'il est omis, celui de l'immeuble. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `insurance_value` | number |  | Valeur d'assurance du bâtiment dans la monnaie du mandat. |
| `insurance_value_date` | date |  | Jour à partir duquel la valeur d'assurance s'applique. |
| `name` | string |  | Nom du bâtiment ; s'il est omis, « rue numéro ». |
| `note` | string |  | Remarque interne ; jamais dans le bail ni dans une lettre. |
| `property` | Valeur : id ou code | oui | Immeuble auquel appartient le bâtiment : son id. Ne change que tant que l'immeuble est en brouillon. |
| `street` | string |  | Rue ; si elle est omise, celle de l'immeuble. |
| `volume_m3` | number |  | Volume en m³ (SIA 416). |
| `year_built` | integer |  | Année de construction. |
| `year_renovated` | integer |  | Année de la dernière rénovation. |
| `zip` | string |  | NPA ; s'il est omis, celui de l'immeuble. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
