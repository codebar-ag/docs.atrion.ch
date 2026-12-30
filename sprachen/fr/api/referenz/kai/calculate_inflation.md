---
description: "atrion API calculate_inflation (POST /op/calculate.inflation): Calcule de combien un loyer net non indexé peut augmenter pour compenser le renchérissement : …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_inflation

`POST /api/atrion/v1/op/calculate.inflation`

Calcule de combien un loyer net non indexé peut augmenter pour compenser le renchérissement : au plus 40 pour cent de la hausse de l'indice des prix à la consommation, repris du registre. Ce n'est qu'un facteur : les autres (coûts, renchérissement, délai, formule, ce que des modifications antérieures ont laissé ouvert) n'y sont pas compris.

| Propriété | Valeur |
|---|---|
| Outil MCP | `calculate_inflation` |
| Droit | atrion User |
| Type | lecture |
| Opération | `calculate.inflation` version 1 |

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
