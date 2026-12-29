---
description: "atrion API privacy_request_archive (POST /privacy_requests/{id}/archive): Archive une demande de protection des données."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_archive

`POST /api/atrion/v1/privacy_requests/{id}/archive`

Archive une demande de protection des données. L'enregistrement reste stocké, rien n'est supprimé, mais il ne peut pas être restauré.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_archive` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `privacy_request.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
