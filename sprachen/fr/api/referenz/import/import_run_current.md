---
description: "atrion API import_run_current (POST /import_runs/current): Si cette instance a déjà été remplie par un import, et par lequel."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_current

`POST /api/atrion/v1/import_runs/current`

Si cette instance a déjà été remplie par un import, et par lequel.

| Propriété | Valeur |
|---|---|
| Outil MCP | `import_run_current` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `import_run.current` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
