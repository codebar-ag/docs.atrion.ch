---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Termine une exécution d'import en cours et enregistre son rapport : nombres par type de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Termine une exécution d'import en cours et enregistre son rapport : nombres par type de données, aucune donnée personnelle. Uniquement l'utilisateur qui a démarré l'exécution ou atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `import_run_finish` |
| Droit | atrion User |
| Type | écriture |
| Opération | `import_run.finish` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `report` | objet | oui | Uniquement des nombres, par type de données : {"contact": {"source": 1916, "created": 1900, "skipped": 10, "refused": 6}}. Noms en snake_case, nombres d'au moins 0 ; jamais de valeurs d'enregistrements. Signification fixe : source (enregistrements dans l'ancien système), created, updated, skipped (omis volontairement), refused (refusés par atrion), merged ; d'autres sont admis. |
