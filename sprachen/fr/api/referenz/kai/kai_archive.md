---
description: "atrion API kai_archive (POST /op/kai.archive): Archive une conversation avec Kai, avec ou sans avis de la personne."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_archive

`POST /api/atrion/v1/op/kai.archive`

Archive une conversation avec Kai, avec ou sans avis de la personne. Les atrion Administrator lisent l'avis dans l'audit.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_archive` |
| Droit | atrion_kai.group_kai |
| Type | écriture |
| Opération | `kai.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `feedback` | string: `good`, `bad` |  | Si la conversation a aidé. Seulement ce que la personne a dit, jamais son propre avis. |
| `feedback_text` | string |  | Ce qui était bon ou faux, dans les mots de la personne ; seulement avec feedback. |
| `id` | uuid | oui | Id de la conversation. |
