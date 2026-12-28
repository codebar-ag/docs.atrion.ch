---
description: "atrion API kai_ask (POST /op/kai.ask): Interroge Kai, l'expert de la gérance immobilière suisse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Interroge Kai, l'expert de la gérance immobilière suisse. Kai répond à partir de son savoir, des données d'atrion que la personne voit et d'internet, et cite la source de chaque affirmation. La question est envoyée au fournisseur d'IA de Kai ; elle reste chez la personne qui l'a posée et dans le journal d'audit. Pour répondre vous-même à partir des passages, utilisez kai.search.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_ask` |
| Droit | atrion_kai.group_kai |
| Type | écriture |
| Opération | `kai.ask` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `conversation` | uuid |  | Conversation que cette question poursuit. |
| `text` | string | oui | La question. |
