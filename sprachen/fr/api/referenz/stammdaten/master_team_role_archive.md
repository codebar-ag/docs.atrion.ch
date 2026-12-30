---
description: "atrion API master_team_role_archive (POST /master_team_roles/{id}/archive): Archive un rôle dans une équipe."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_team_role_archive

`POST /api/atrion/v1/master_team_roles/{id}/archive`

Archive un rôle dans une équipe. L'enregistrement reste stocké et peut être restauré dans atrion ; rien n'est supprimé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `master_team_role_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `master_team_role.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
