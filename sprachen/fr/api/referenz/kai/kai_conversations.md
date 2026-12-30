---
description: "atrion API kai_conversations (POST /op/kai.conversations): Liste les conversations avec Kai de la personne qui demande, jamais celles d'autrui."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversations

`POST /api/atrion/v1/op/kai.conversations`

Liste les conversations avec Kai de la personne qui demande, jamais celles d'autrui.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_conversations` |
| Droit | atrion_kai.group_kai |
| Type | lecture |
| Opération | `kai.conversations` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `archived` | boolean |  | True : les archivées à la place. |
| `limit` | integer |  | Nombre maximal de conversations. |
| `offset` | integer |  | Conversations à sauter. |
| `text` | string |  | Mots du titre ou d'une question. |
