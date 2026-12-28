---
description: "atrion API rent_index_lookup (POST /op/rent_index.lookup): Les deux chiffres sur lesquels repose un loyer en Suisse, pour un jour : le taux d'intérêt de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_index_lookup

`POST /api/atrion/v1/op/rent_index.lookup`

Les deux chiffres sur lesquels repose un loyer en Suisse, pour un jour : le taux d'intérêt de référence en vigueur et le dernier indice des prix à la consommation publié. Ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `rent_index_lookup` |
| Droit | atrion User |
| Type | lecture |
| Opération | `rent_index.lookup` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `base_month` | date |  | Base de l'indice des prix, pour le comparer à une valeur antérieure sur cette base ; sans indication, la base sur laquelle l'OFS publiait à l'époque. |
| `date` | date | oui | Le jour à consulter. |
