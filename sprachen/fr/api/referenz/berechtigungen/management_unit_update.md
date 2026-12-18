---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Modifie des champs de la gérance."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Modifie des champs de la gérance. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `management_unit_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `management_unit.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `address_contact` | Valeur : id ou code |  | Adresse et expéditeur des lettres de cette gérance. |
| `code` | string |  | Clé technique fixe ; sans elle, la gérance reçoit le prochain numéro libre (valeur de départ dans les paramètres). |
| `name` | string |  | Nom |
| `sequence` | integer |  | Séquence |
| `teams` | Liste de Valeur : id ou code |  | Les équipes qui travaillent pour cette gérance. |
| `users` | Liste de Valeur : id ou code |  | Les atrion User qui voient les mandats de cette gérance. |
