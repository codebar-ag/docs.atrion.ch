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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
