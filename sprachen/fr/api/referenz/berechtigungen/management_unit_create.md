---
description: "atrion API management_unit_create (POST /management_units): Crée une gérance."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_create

`POST /api/atrion/v1/management_units`

Crée une gérance. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `management_unit_create` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `management_unit.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string | oui | Clé technique fixe ; REST, MCP et l'importateur désignent la valeur par elle. |
| `name` | string | oui | Nom |
| `sequence` | integer |  | Séquence |
| `address_contact` | Valeur : id ou code |  | Adresse et expéditeur des lettres de cette gérance. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_date` | date-time |  | Importé le |
| `users` | Liste de Valeur : id ou code |  | Les atrion User qui voient les mandats de cette gérance. |
| `teams` | Liste de Valeur : id ou code |  | Les équipes qui travaillent pour cette gérance. |
