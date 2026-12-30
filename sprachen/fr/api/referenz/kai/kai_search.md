---
description: "atrion API kai_search (POST /op/kai.search): Trouve des passages sur la gérance immobilière suisse dans le savoir de Kai : lois, arrêts, autorités, manuels …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_search

`POST /api/atrion/v1/op/kai.search`

Trouve des passages sur la gérance immobilière suisse dans le savoir de Kai : lois, arrêts, autorités, manuels et articles sur le bail, la propriété par étages, l'administration, la construction et l'évaluation. Chaque passage a une courte citation et sa source : tout ce qui en est repris doit nommer l'autorité ou l'auteur, le titre et la date, avec le lien. standing dit si cela vaut encore.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_search` |
| Droit | atrion_kai.group_kai |
| Type | lecture |
| Opération | `kai.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Écarter les règles de tous les autres cantons ; sans indication, chaque passage nomme le sien. |
| `history` | boolean |  | Aussi ce qui valait avant, pour une question sur le passé ou sur un changement ; la règle d'aujourd'hui l'accompagne. Sans indication, les mots du texte décident. |
| `limit` | integer |  | Nombre maximal de passages. |
| `text` | string | oui | Question ou mots, dans n'importe quelle langue. Les termes allemands de la loi et l'article trouvent le plus : «Mietzinsherabsetzung Mangel OR 259d». |
