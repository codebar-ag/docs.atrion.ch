---
description: "atrion API calculate_index_rent (POST /op/calculate.index_rent): Calcule un loyer indexé pour un nouvel indice des prix à la consommation, repris du registre."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_index_rent

`POST /api/atrion/v1/op/calculate.index_rent`

Calcule un loyer indexé pour un nouvel indice des prix à la consommation, repris du registre. Seulement pour un bail qui le convient et lie le bailleur pour cinq ans au moins ; ce que le bail dit du seuil ou de la part prime.

| Propriété | Valeur |
|---|---|
| Outil MCP | `calculate_index_rent` |
| Droit | atrion User |
| Type | lecture |
| Opération | `calculate.index_rent` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `base_month` | date |  | Le mois dont l'indice vaut 100 points, comme dans le bail ; par défaut : une base commune aux deux mois. |
| `month_from` | date | oui | Un jour quelconque du mois dont l'indice sert de base au loyer. |
| `month_to` | date | oui | Un jour quelconque du mois dont l'indice compte maintenant. |
| `rent` | number | oui | Loyer net avant la modification en francs, sans frais accessoires. |
