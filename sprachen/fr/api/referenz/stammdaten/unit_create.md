---
description: "atrion API unit_create (POST /units): Crée un objet."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create

`POST /api/atrion/v1/units`

Crée un objet. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `admin_number` | string |  | Numéro administratif du logement (RegBL). |
| `ancillary_rooms` | string |  | Locaux annexes, p. ex. cave 12. |
| `area_m2` | number |  | Surface locative en m². |
| `building` | Valeur : id ou code |  | Bâtiment de l'objet : son id. Obligatoire sauf pour les types d'objet extérieurs ; si l'immeuble a exactement un bâtiment, celui-ci est pris. |
| `ewid` | integer |  | Identificateur fédéral de logement (RegBL), 1 à 999, unique dans le bâtiment ; uniquement pour les types d'objet avec EWID. |
| `floor` | Valeur : id ou code (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Étage : id ou code de atrion.master.floor, p. ex. og2. |
| `import_date` | date-time |  | Importé le |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `lease_name` | string |  | Nom dans le bail ; par défaut le nom. |
| `name` | string |  | Nom ; s'il est omis, proposé à partir du type, des pièces, de l'étage et de la position. |
| `number` | string |  | Numéro d'objet, unique dans l'immeuble, p. ex. 101 ; s'il est omis, le prochain numéro libre. |
| `oto_id` | string |  | Id de la prise fibre optique (OTO). |
| `physical_number` | string |  | Numéro physique du logement (RegBL). |
| `position` | string |  | Position à l'étage, p. ex. gauche. |
| `property` | Valeur : id ou code | oui | Immeuble auquel appartient l'objet : son id. Reste avec l'objet. |
| `room_height` | number |  | Hauteur sous plafond en m. |
| `rooms` | number |  | Pièces par pas de 0.5, p. ex. 3.5. |
| `shared_use` | string |  | Usage partagé, p. ex. jardin. |
| `type` | Valeur : id ou code (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) | oui | Type d'objet : id ou code de atrion.master.unit.type. |
| `usage` | Valeur : id ou code (`residential`, `commercial`, `mixed`) |  | Utilisation : id ou code de atrion.master.unit.usage ; par défaut selon le type d'objet. |
| `vacancy_reason` | Valeur : id ou code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Motif de la vacance actuelle ; à la création, le motif de la première vacance : id ou code de atrion.master.vacancy.reason, par défaut vacant (first_letting pour un nouveau bâtiment). |
| `value_quota` | number |  | Quote-part en pour mille (propriété par étages). |
