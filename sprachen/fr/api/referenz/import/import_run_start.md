---
description: "atrion API import_run_start (POST /import_runs/start): Annonce l'import de cette instance avant son premier enregistrement."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/import_runs/start`

Annonce l'import de cette instance avant son premier enregistrement. Un deuxième import est refusé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `import_run_start` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `import_run.start` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `importer_version` | string |  | Version du programme qui importe. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | oui | Ancien système dont proviennent les données. |
