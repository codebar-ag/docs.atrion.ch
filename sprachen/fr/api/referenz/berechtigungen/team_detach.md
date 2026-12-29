---
description: "atrion API team_detach (POST /teams/{id}/detach): Détache une équipe d'un mandat ou d'une gérance : ses membres ne le voient plus, sauf si une autre équipe …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_detach

`POST /api/atrion/v1/teams/{id}/detach`

Détache une équipe d'un mandat ou d'une gérance : ses membres ne le voient plus, sauf si une autre équipe ou affectation le permet. Pas affectée : rien ne change.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_detach` |
| Droit | atrion User |
| Type | écriture |
| Opération | `team.detach` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `management_unit` | Valeur : id ou code |  | La gérance, avec tous ses mandats : id ou code. Indiquez ceci ou mandate ; uniquement atrion Administrator. |
| `mandate` | Valeur : id ou code |  | Le mandat : son id. Indiquez ceci ou management_unit. |
