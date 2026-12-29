---
description: "atrion API inbox_entry_file (POST /inbox_entries/{id}/file): Classe un document de l'entrée dans ses enregistrements, avec une référence."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_file

`POST /api/atrion/v1/inbox_entries/{id}/file`

Classe un document de l'entrée dans ses enregistrements, avec une référence. Refusé tant qu'il manque quelque chose (voir missing dans inbox_entry.read). Dès lors, c'est un document (document.read) de son mandat.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_file` |
| Droit | atrion_inbox.group_inbox |
| Type | écriture |
| Opération | `inbox_entry.file` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
