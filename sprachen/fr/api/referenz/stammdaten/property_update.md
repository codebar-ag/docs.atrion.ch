---
description: "atrion API property_update (PATCH /properties/{id}): Changes fields of a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_update

`PATCH /api/atrion/v1/properties/{id}`

Changes fields of a property. Fields left out stay as they are.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `property.update` version 1 |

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
| `city` | string |  | Place; for Switzerland the official locality of the postcode. |
| `country` | Valeur : id ou code |  | Country: id or ISO code; default Switzerland. |
| `date_start` | date |  | Début de la gérance ; par défaut aujourd'hui. |
| `egrid` | string |  | Federal land register id of the plot (EGRID): CH and 12 digits; unique. |
| `house_number` | string |  | Numéro de maison. |
| `mandate` | Valeur : id ou code |  | Mandate the property belongs to: its id. Changes only in draft. |
| `market_value` | number |  | Market value in the currency of the mandate. |
| `name` | string |  | Name of the property; «street number» when left out. |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Property number, unique in the whole instance, e.g. 12; proposed from the sequence when left out. No «/», which separates property and unit (12/101). |
| `street` | string |  | Rue. |
| `tax_value` | number |  | Tax value in the currency of the mandate. |
| `type` | Valeur : id ou code (`residential`, `commercial`, `mixed`, `parking`, `land`) |  | Kind of property: id or code of atrion.master.property.type. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act). |
| `zip` | string |  | NPA. |
