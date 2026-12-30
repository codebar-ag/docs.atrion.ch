---
description: "atrion API kai_conversation (POST /op/kai.conversation): Lit une des propres conversations de la personne avec Kai : chaque question avec sa réponse, ses …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversation

`POST /api/atrion/v1/op/kai.conversation`

Lit une des propres conversations de la personne avec Kai : chaque question avec sa réponse, ses sources, les affirmations sans source et le canton des règles. C'est aussi ainsi que l'on obtient une réponse qui n'a pas été attendue.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_conversation` |
| Droit | atrion_kai.group_kai |
| Type | lecture |
| Opération | `kai.conversation` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `id` | uuid | oui | Id de la conversation. |
