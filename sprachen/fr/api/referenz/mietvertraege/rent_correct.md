---
description: "atrion API rent_correct (POST /rents/{id}/correct): Corrige un loyer mal saisi ou encore provisoire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_correct

`POST /api/atrion/v1/rents/{id}/correct`

Corrige un loyer mal saisi ou encore provisoire. Pour un nouveau loyer dès un jour donné, utiliser rent.create.

| Propriété | Valeur |
|---|---|
| Outil MCP | `rent_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `rent.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_start` | date |  | Premier jour corrigé ; le loyer précédent prend fin la veille. |
| `components` | Liste de object |  | La liste complète des composantes, chacune une fois. |
| `ancillary_costs` | Liste de object |  | La liste complète des frais accessoires cités dans le bail, chacun une fois. Seuls ceux-ci peuvent être facturés. |
| `due_months` | string ou null |  | Mois où le loyer est dû, p. ex. 1, 4, 7, 10 pour chaque trimestre ; null : chaque mois. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Pourquoi ce loyer s'applique : initial (loyer initial), adjustment (adaptation) ou correction. |
| `is_step` | boolean |  | Si le bail fixe lui-même ce loyer à l'avance (loyer échelonné). |
| `is_contested` | boolean |  | Si le locataire conteste ce loyer. |
| `note` | string ou null |  | Remarque corrigée ; null la supprime. |
| `reference_rate` | number ou null |  | Taux hypothécaire de référence en pour cent sur lequel se fonde le loyer, p. ex. 1.25 ; 0 : inconnu. Sans indication, pour le premier loyer : celui du jour du bail ; pour un loyer ultérieur : celui du loyer précédent. Jamais proposé pour un loyer importé. |
| `index_month` | date ou null |  | Mois de l'indice des prix à la consommation sur lequel se fonde le loyer : un jour quelconque de ce mois, renvoyé comme le premier. Sans indication, pour le premier loyer : celui du jour du bail ; pour un loyer ultérieur : celui du loyer précédent. Jamais proposé pour un loyer importé. |
| `index_base_month` | date ou null |  | Mois dont l'indice est de 100 points. Sans indication : la base sur laquelle l'Office fédéral de la statistique a publié l'indice de ce mois. |
| `index_value` | number ou null |  | Indice de ce mois sur cette base ; sans indication : du registre (price_index.search). 0 : inconnu. |
| `cost_date` | date ou null |  | Niveau des coûts : jusqu'à ce jour, le loyer couvre la hausse des coûts. Sans indication, pour le premier loyer : celui du jour du bail ; pour un loyer ultérieur : celui du loyer précédent. Jamais proposé pour un loyer importé. |
| `reference_rate_possible` | number ou null |  | Taux de référence qui serait possible, s'il diffère ; 0 : le même. |
| `index_month_possible` | date ou null |  | Mois de l'indice qui serait possible, s'il diffère. |
| `index_base_month_possible` | date ou null |  | Base de l'indice qui serait possible ; sans indication, comme pour index_base_month. |
| `index_value_possible` | number ou null |  | Indice qui serait possible ; sans indication, comme pour index_value. 0 : le même. |
| `cost_date_possible` | date ou null |  | Niveau des coûts qui serait possible, s'il diffère. |
| `reservation` | string ou null |  | Ce que le bailleur se réserve, en francs ou en pour cent du loyer (art. 18 OBLF). |
| `correction_note` | string |  | Pourquoi il est corrigé ; obligatoire pour un loyer définitif. |
