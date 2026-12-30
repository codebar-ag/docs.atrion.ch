---
description: "atrion API data_summary (POST /op/data.summary): Compte des enregistrements et additionne des montants, au total et par groupe : objets vacants par …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_summary

`POST /api/atrion/v1/op/data.summary`

Compte des enregistrements et additionne des montants, au total et par groupe : objets vacants par immeuble, loyers par mandat, baux qui se terminent par mois. À utiliser pour tout chiffre portant sur plusieurs enregistrements, au lieu de compter ou d'additionner une liste. Seulement les enregistrements que la personne voit.

| Propriété | Valeur |
|---|---|
| Outil MCP | `data_summary` |
| Droit | atrion User |
| Type | lecture |
| Opération | `data.summary` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `at` | date |  | Jour de référence, là où la recherche de la ressource le connaît ; rent et target_rent prennent aujourd'hui sans indication. |
| `filter` | Liste de object |  | Conditions sur des champs, les mêmes que pour la recherche de cette ressource. |
| `group_by` | Liste de string |  | Au plus deux champs ; aucun : tout en un seul chiffre. Autorisés : mandate : groupe par type, state, management_unit, management_scope, vat_liable, date_start:month, date_start:year ; property : groupe par mandate, type, ownership_form, canton, municipality, city, state, date_start:month, date_start:year, somme de market_value, tax_value ; building : groupe par mandate, property, canton, municipality, city, year_built, somme de insurance_value, volume_m3 ; unit : groupe par mandate, property, building, type, usage, floor, rooms, occupancy_state, vacancy_reason, fit_out_standard, somme de area_m2 ; occupancy : groupe par mandate, property, kind, vacancy_reason, counts_vacant, date_start:month, date_start:year, date_end:month, date_end:year ; lease : groupe par mandate, property, type, state, date_start:month, date_start:year, date_end:month, date_end:year, date_fixed_end:month, date_fixed_end:year ; rent : groupe par mandate, property, state, reason, somme de net, charges, gross ; target_rent : groupe par mandate, property, somme de net, charges, gross ; lease_deposit : groupe par mandate, property, type, state, institution, date_paid:month, date_paid:year, somme de amount_agreed, amount_paid ; lease_termination : groupe par terminated_by, kind, reason, date_received:month, date_received:year, date_end:month, date_end:year. |
| `limit` | integer |  | Nombre maximal de groupes, les plus grands d'abord. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `occupancy`, `lease`, `rent`, `target_rent`, `lease_deposit`, `lease_termination` | oui | Ce qu'il faut compter. |
| `sums` | Liste de string |  | Champs à additionner. |
