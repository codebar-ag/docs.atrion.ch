---
description: "atrion API master_industry_update (PATCH /master_industries/{id}): Modifie des champs de la branche ou profession."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_update

`PATCH /api/atrion/v1/master_industries/{id}`

Modifie des champs de la branche ou profession. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `master_industry_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `master_industry.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string |  | Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `name` | string |  | Nom |
| `sequence` | integer |  | Séquence |
