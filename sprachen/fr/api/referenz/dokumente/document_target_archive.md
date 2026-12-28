---
description: "atrion API document_target_archive (POST /document_targets/{id}/archive): Archive un document requis."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_archive

`POST /api/atrion/v1/document_targets/{id}/archive`

Archive un document requis. L'enregistrement reste stocké et peut être restauré ; rien n'est supprimé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_target_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_target.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
