---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Termine l'import après son dernier enregistrement, avec le nombre d'enregistrements créés."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Termine l'import après son dernier enregistrement, avec le nombre d'enregistrements créés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `import_run_finish` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `import_run.finish` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `counts` | objet |  | Nombre d'enregistrements créés par type : ``{type: nombre}``. |
