---
description: "atrion API import_run_revert (POST /import_runs/{id}/revert): Supprime les enregistrements créés par une exécution d'import (affiliations, mandats avec leur …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_revert

`POST /api/atrion/v1/import_runs/{id}/revert`

Supprime les enregistrements créés par une exécution d'import (affiliations, mandats avec leur société, parties, paramètres, communications, comptes bancaires, adresses, contacts), dans l'ordre inverse du chargement. Les enregistrements que l'exécution a seulement modifiés restent. Uniquement avant la mise en service ; uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `import_run_revert` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `import_run.revert` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
