---
description: "atrion API rent_create (POST /rents): Crée un loyer."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_create

`POST /api/atrion/v1/rents`

Crée un loyer. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `rent_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `rent.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `ancillary_costs` | Liste de object |  | La liste complète des frais accessoires cités dans le bail, chacun une fois. Seuls ceux-ci peuvent être facturés. Si le bail a un forfait pour tout sans rien nommer, all_costs avec flat_rate en tient lieu. |
| `components` | Liste de object |  | La liste complète des composantes, chacune une fois. |
| `cost_date` | date |  | Niveau des coûts : jusqu'à ce jour, le loyer couvre la hausse des coûts. Sans indication, pour le premier loyer : celui du jour du bail ; pour un loyer ultérieur : celui du loyer précédent. Jamais proposé pour un loyer importé. |
| `cost_date_possible` | date |  | Niveau des coûts qui serait possible, s'il diffère. |
| `date_start` | date |  | Premier jour ; par défaut aujourd'hui, pour le premier loyer le début du bail. Le loyer précédent prend fin la veille. |
| `due_months` | Liste de integer |  | Mois où le loyer est dû, p. ex. 1, 4, 7 et 10 pour chaque trimestre ; null : chaque mois. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `index_base_month` | date |  | Mois dont l'indice est de 100 points. Sans indication : la base sur laquelle l'Office fédéral de la statistique a publié l'indice de ce mois. |
| `index_base_month_possible` | date |  | Base de l'indice qui serait possible ; sans indication, comme pour index_base_month. |
| `index_month` | date |  | Mois de l'indice des prix à la consommation sur lequel se fonde le loyer : un jour quelconque de ce mois, renvoyé comme le premier. Sans indication, pour le premier loyer : celui du jour du bail ; pour un loyer ultérieur : celui du loyer précédent. Jamais proposé pour un loyer importé. |
| `index_month_possible` | date |  | Mois de l'indice qui serait possible, s'il diffère. |
| `index_value` | number |  | Indice de ce mois sur cette base ; sans indication : du registre (price_index.search). 0 : inconnu. |
| `index_value_possible` | number |  | Indice qui serait possible ; sans indication, comme pour index_value. 0 : le même. |
| `is_contested` | boolean |  | Si le locataire conteste ce loyer. |
| `is_step` | boolean |  | Si le bail fixe lui-même ce loyer à l'avance (loyer échelonné). True pour un loyer supplémentaire saisi tant que le bail est en brouillon, sauf indication contraire. |
| `lease` | Valeur : id ou code | oui | Bail : son id. |
| `note` | string |  | Remarque. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Pourquoi ce loyer s'applique : initial (loyer initial), adjustment (adaptation) ou correction ; proposé sans indication. |
| `reference_rate` | number |  | Taux hypothécaire de référence en pour cent sur lequel se fonde le loyer, p. ex. 1.25 ; 0 : inconnu. Sans indication, pour le premier loyer : celui du jour du bail ; pour un loyer ultérieur : celui du loyer précédent. Jamais proposé pour un loyer importé. |
| `reference_rate_possible` | number |  | Taux de référence qui serait possible, s'il diffère ; 0 : le même. |
| `reservation` | string |  | Ce que le bailleur se réserve, en francs ou en pour cent du loyer (art. 18 OBLF). |
