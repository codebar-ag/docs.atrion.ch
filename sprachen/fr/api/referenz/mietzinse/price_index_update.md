---
description: "atrion API price_index_update (PATCH /price_indexes/{id}): Modifie des champs de l'indice des prix à la consommation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_update

`PATCH /api/atrion/v1/price_indexes/{id}`

Modifie des champs de l'indice des prix à la consommation. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `price_index_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `price_index.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `base_month` | date |  | Base de l'indice : le mois dont l'indice est 100. Seules des valeurs sur la même base sont comparables. |
| `month` | date |  | Premier jour du mois. |
| `published_on` | date |  | Null : considéré comme publié dès le deuxième mois qui suit le mois. |
| `value` | number |  | Indice total de l'Office fédéral de la statistique (OFS). Une valeur modifiée ici est conservée, quoi qu'apporte une mise à jour. |
