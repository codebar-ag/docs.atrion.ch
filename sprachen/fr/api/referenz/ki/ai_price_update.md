---
description: "atrion API ai_price_update (PATCH /ai_prices/{id}): Modifie des champs du prix d'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_update

`PATCH /api/atrion/v1/ai_prices/{id}`

Modifie des champs du prix d'IA. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_price_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_price.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `cache_read_price` | number |  | Un million de jetons lus dans le cache, dans la monnaie. S'il manque dans un nouveau prix, celui de la question s'applique. |
| `cache_write_price` | number |  | Un million de jetons écrits dans le cache, dans la monnaie. S'il manque dans un nouveau prix, celui de la question s'applique. |
| `chf_rate` | number |  | Ce que coûte une unité de la monnaie en CHF. Un nouveau prix en a besoin, sauf en CHF, où il vaut 1. |
| `currency` | string: `CHF`, `USD`, `EUR` |  | Monnaie des prix. Si elle manque dans un nouveau prix, USD s'applique. |
| `date_start` | date |  | Premier jour de validité du prix. S'il manque dans un nouveau prix, c'est aujourd'hui. |
| `input_price` | number |  | Un million de jetons de la question, dans la monnaie. |
| `markup_percent` | number |  | Supplément sur le prix du fournisseur, en pour cent. S'il manque dans un nouveau prix, celui des paramètres s'applique. |
| `model` | string |  | Nom du modèle, tel qu'il figure dans les appels (ai_usage.search). |
| `output_price` | number |  | Un million de jetons de la réponse, dans la monnaie. |
| `page_price` | number |  | 1000 pages, dans la monnaie, pour un modèle facturé à la page. |
| `provider` | Valeur : id ou code |  | Fournisseur |
