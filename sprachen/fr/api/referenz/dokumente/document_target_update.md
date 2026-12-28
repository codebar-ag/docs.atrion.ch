---
description: "atrion API document_target_update (PATCH /document_targets/{id}): Modifie des champs du document requis."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_update

`PATCH /api/atrion/v1/document_targets/{id}`

Modifie des champs du document requis. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_target_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_target.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `notice_days` | integer |  | Jours avant la fin de validité à partir desquels le document est considéré comme arrivant à échéance ; par défaut 60. |
