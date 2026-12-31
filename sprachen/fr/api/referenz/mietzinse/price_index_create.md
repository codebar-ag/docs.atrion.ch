---
description: "atrion API price_index_create (POST /price_indexes): Crée une valeur de l'indice des prix à la consommation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_create

`POST /api/atrion/v1/price_indexes`

Crée une valeur de l'indice des prix à la consommation. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `price_index_create` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `price_index.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `base_month` | date | oui | Base de l'indice : le mois dont l'indice est 100. Seules des valeurs sur la même base sont comparables. |
| `month` | date | oui | Premier jour du mois. |
| `published_on` | date |  | Null : considéré comme publié dès le deuxième mois qui suit le mois. |
| `value` | number | oui | Indice total de l'Office fédéral de la statistique (OFS). Une valeur modifiée ici est conservée, quoi qu'apporte une mise à jour. |
