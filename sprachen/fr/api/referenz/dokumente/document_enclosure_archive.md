---
description: "atrion API document_enclosure_archive (POST /document_enclosures/{id}/archive): Archive une annexe."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_archive

`POST /api/atrion/v1/document_enclosures/{id}/archive`

Archive une annexe. L'enregistrement reste stocké et peut être restauré ; rien n'est supprimé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_enclosure_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_enclosure.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
