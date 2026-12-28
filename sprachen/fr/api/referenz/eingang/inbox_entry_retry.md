---
description: "atrion API inbox_entry_retry (POST /inbox_entries/{id}/retry): Lit et reconnaît encore une fois un document de l'entrée en arrière-plan, plus en détail que …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_retry

`POST /api/atrion/v1/inbox_entries/{id}/retry`

Lit et reconnaît encore une fois un document de l'entrée en arrière-plan, plus en détail que la première fois : après une erreur ou si le texte ou les données sont faux. Les données déjà saisies restent.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_retry` |
| Droit | atrion_inbox.group_inbox |
| Type | écriture |
| Opération | `inbox_entry.retry` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |
