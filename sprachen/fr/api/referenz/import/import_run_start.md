---
description: "atrion API import_run_start (POST /op/import_run.start): Démarre une exécution de l'importateur atrion et renvoie son id."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/op/import_run.start`

Démarre une exécution de l'importateur atrion et renvoie son id. Envoyez-le avec chaque lot de l'exécution : l'audit le note à chaque écriture et import_run.revert retrouve les enregistrements créés. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `import_run_start` |
| Droit | atrion User |
| Type | écriture |
| Opération | `import_run.start` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `kind` | string: `dry_run`, `import` | oui | dry_run lorsque les lots sont envoyés avec dry_run, import lorsqu'ils sont enregistrés. |
| `operator` | string |  | Nom de la personne qui exécute l'import dans l'importateur. L'audit et l'exécution la nomment ; l'utilisateur de l'exécution reste l'utilisateur technique de la clé. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | oui | Ancien système d'où proviennent les données. |
