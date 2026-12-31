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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `admin_number` | string |  | Numéro administratif du logement (RegBL). |
| `ancillary_rooms` | Liste de object |  | La liste complète des locaux annexes ; elle remplace les locaux existants. |
| `area_m2` | number |  | Surface locative en m². |
| `building` | Valeur : id ou code |  | Bâtiment de l'objet : son id. Obligatoire sauf pour les types d'objet extérieurs ; si l'immeuble a exactement un bâtiment, celui-ci est pris. |
| `equipment` | Liste de Valeur : id ou code (`dishwasher`, `washing_tower`, `balcony`, `terrace`, `garden_seating`, `lift`, `parquet`, `underfloor_heating`, `fireplace`, `wheelchair`) |  | Équipement, la liste complète : ids ou codes de atrion.master.equipment, p. ex. dishwasher. Filtre : = objets qui l'ont (plusieurs conditions : toutes), in : au moins l'un d'eux. |
| `ewid` | integer |  | Identificateur fédéral de logement (RegBL), 1 à 999, unique dans le bâtiment ; uniquement pour les types d'objet avec EWID. |
| `external_numbers` | Liste de object |  | Numéros à ajouter ou modifier : avec id modifié, sans id ajouté. Un nouveau numéro met fin la veille au numéro ouvert du même type ; aucun n'est supprimé. |
| `fit_out_standard` | Valeur : id ou code (`simple`, `average`, `upscale`, `luxury`) |  | Standard d'aménagement : id ou code de atrion.master.fit.out.standard, p. ex. upscale. |
| `floor` | Valeur : id ou code (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Étage : id ou code de atrion.master.floor, p. ex. og2. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `key_overrides` | Liste de object |  | Dérogations à ajouter ou à modifier : avec id modifiée, sans id ajoutée. Une nouvelle dérogation termine la veille celle en cours de la même clé ; aucune n'est supprimée. |
| `lease_name` | string |  | Nom dans le bail ; par défaut le nom. |
| `lease_note` | string |  | Ce que le bail mentionne encore. |
| `name` | string |  | Nom ; s'il est omis, proposé à partir du type, des pièces, de l'étage et de la position. |
| `note` | string |  | Remarque interne ; jamais dans le bail ni dans une lettre. |
| `number` | string |  | Numéro d'objet, unique dans l'immeuble, p. ex. 101 ; s'il est omis, le prochain numéro libre. |
| `oto_id` | string |  | Id de la prise fibre optique (OTO) : le numéro externe ouvert du type fibre_oto ; le définir ajoute ou modifie ce numéro. |
| `physical_number` | string |  | Numéro physique du logement (RegBL). |
| `position` | string |  | Position à l'étage, p. ex. gauche. |
| `property` | Valeur : id ou code | oui | Immeuble auquel appartient l'objet : son id. Reste avec l'objet. |
| `room_height` | number |  | Hauteur sous plafond en m. |
| `rooms` | number |  | Pièces par pas de 0.5, p. ex. 3.5. |
| `shared_use` | Liste de Valeur : id ou code (`laundry`, `drying`, `bicycle`, `garden`, `hobby`, `roof_terrace`) |  | Locaux et surfaces partagés avec d'autres, la liste complète : ids ou codes de atrion.master.shared.facility, p. ex. laundry. |
| `target_rent` | Liste de object |  | Ce pour quoi l'objet doit être loué, dès son premier jour : la liste complète des composantes avec un loyer net supérieur à 0. Obligatoire, sauf en propriété par étages et pour l'usage propre (vacancy_reason own_use). Modifications ultérieures : target_rent.create. |
| `target_rent_start` | date |  | Premier jour de target_rent ; par défaut le premier jour de l'objet. Pour un objet plus ancien que ce que l'on sait de son loyer ; au plus tard aujourd'hui. |
| `type` | Valeur : id ou code (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) | oui | Type d'objet : id ou code de atrion.master.unit.type. |
| `usage` | Valeur : id ou code (`residential`, `commercial`, `mixed`) |  | Utilisation : id ou code de atrion.master.unit.usage ; par défaut selon le type d'objet. |
| `vacancy_reason` | Valeur : id ou code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Motif de la vacance actuelle ; à la création, le motif de la première vacance : id ou code de atrion.master.vacancy.reason, par défaut vacant (first_letting pour un nouveau bâtiment). |
| `value_quota` | number |  | Quote-part en pour mille (propriété par étages). |
