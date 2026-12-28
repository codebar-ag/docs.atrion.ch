---
description: "atrion API kai_sources (POST /op/kai.sources): Liste les sources du savoir de Kai avec leur type, leur thème et leur date, les plus récentes d'abord, et …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Liste les sources du savoir de Kai avec leur type, leur thème et leur date, les plus récentes d'abord, et leur nombre par type et par thème.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_sources` |
| Droit | atrion_kai.group_kai |
| Type | lecture |
| Opération | `kai.sources` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `kind` | string |  | Uniquement les sources de ce type : son code dans kinds. |
| `limit` | integer |  | Nombre maximal de sources. |
| `offset` | integer |  | Nombre de sources à sauter. |
| `text` | string |  | Mots du titre, du thème ou de l'auteur. |
| `topic` | string |  | Uniquement les sources de ce thème : son code dans topics. |
