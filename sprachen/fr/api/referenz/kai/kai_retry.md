---
description: "atrion API kai_retry (POST /op/kai.retry): Pose à nouveau les questions d'une conversation auxquelles Kai n'a pas pu répondre, sans attendre : la réponse se …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_retry

`POST /api/atrion/v1/op/kai.retry`

Pose à nouveau les questions d'une conversation auxquelles Kai n'a pas pu répondre, sans attendre : la réponse se lit avec kai.conversation.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_retry` |
| Droit | atrion_kai.group_kai |
| Type | écriture |
| Opération | `kai.retry` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `id` | uuid | oui | Id de la conversation. |
