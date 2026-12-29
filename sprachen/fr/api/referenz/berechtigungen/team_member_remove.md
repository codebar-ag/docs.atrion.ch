---
description: "atrion API team_member_remove (POST /team_members/{id}/remove): Retire une personne d'une équipe : l'accès aux mandats de l'équipe prend fin aussitôt, sauf …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_member_remove

`POST /api/atrion/v1/team_members/{id}/remove`

Retire une personne d'une équipe : l'accès aux mandats de l'équipe prend fin aussitôt, sauf si une autre équipe le donne. L'affiliation reste dans l'historique. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_member_remove` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `team_member.remove` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
