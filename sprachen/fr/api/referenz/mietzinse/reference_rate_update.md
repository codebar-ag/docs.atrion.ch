---
description: "atrion API reference_rate_update (PATCH /reference_rates/{id}): Modifie des champs du taux d'intérêt de référence."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# reference_rate_update

`PATCH /api/atrion/v1/reference_rates/{id}`

Modifie des champs du taux d'intérêt de référence. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `reference_rate_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `reference_rate.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_start` | date |  | Premier jour de validité du taux ; il s'applique jusqu'au suivant. |
| `rate` | number |  | Taux en pour cent, par pas de 0.25. |
| `source_url` | string |  | Publication de l'Office fédéral du logement (OFL) ; à défaut, la page de l'office. |
