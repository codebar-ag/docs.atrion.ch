---
description: "atrion API master_data_lists (POST /op/master_data.lists): Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_data_lists

`POST /api/atrion/v1/op/master_data.lists`

Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec id, code, libellés en allemand, français, italien et anglais, position et indicateur actif. L'importateur y vérifie ses correspondances de codes.

| Propriété | Valeur |
|---|---|
| Outil MCP | `master_data_lists` |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_data.lists` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
