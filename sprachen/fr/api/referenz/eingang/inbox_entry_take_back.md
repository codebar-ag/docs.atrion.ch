---
description: "atrion API inbox_entry_take_back (POST /inbox_entries/{id}/take_back): Reprend un document classé dans l'entrée, par exemple s'il a été classé dans le …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_take_back

`POST /api/atrion/v1/inbox_entries/{id}/take_back`

Reprend un document classé dans l'entrée, par exemple s'il a été classé dans le mauvais mandat : aucun enregistrement ne l'affiche plus, sa référence reste. Une nouvelle version n'est pas reprise.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_take_back` |
| Droit | atrion_inbox.group_inbox |
| Type | écriture |
| Opération | `inbox_entry.take_back` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
