---
description: "atrion API calculate_reference_rate (POST /op/calculate.reference_rate): Calcule de combien un loyer net peut augmenter ou doit baisser quand le taux …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_reference_rate

`POST /api/atrion/v1/op/calculate.reference_rate`

Calcule de combien un loyer net peut augmenter ou doit baisser quand le taux hypothécaire de référence a bougé d'un pas de 0.25 point. Pour plus d'un pas, aucune source officielle ne donne les taux : l'appel est refusé, et il faut le dire. Ce n'est qu'un facteur : les autres (coûts, renchérissement, délai, formule, ce que des modifications antérieures ont laissé ouvert) n'y sont pas compris.

| Propriété | Valeur |
|---|---|
| Outil MCP | `calculate_reference_rate` |
| Droit | atrion User |
| Type | lecture |
| Opération | `calculate.reference_rate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `rate_from` | number | oui | Taux de référence sur lequel repose le loyer, en pour cent. |
| `rate_to` | number | oui | Taux de référence actuel, en pour cent. |
| `rent` | number | oui | Loyer net avant la modification en francs, sans frais accessoires. |
