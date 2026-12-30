---
description: "atrion API kai_sources (POST /op/kai.sources): Liste les sources des connaissances de Kai avec type, titre, numéro, origine, date et statut, les plus …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Liste les sources des connaissances de Kai avec type, titre, numéro, origine, date et statut, les plus récentes d'abord, et leur nombre par catégorie, thème, type, origine, statut et année.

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
| `art` | string |  | Seulement les sources de ce type, p. ex. Gesetz : son code dans filters.arts. |
| `descending` | boolean |  | Avec sort : dans l'ordre inverse. |
| `historical` | boolean |  | Aussi ce qui ne vaut plus ; false l'écarte, sauf si status le demande. |
| `kind` | string |  | Uniquement les sources de ce type : son code dans kinds. |
| `limit` | integer |  | Nombre maximal de sources. |
| `offset` | integer |  | Nombre de sources à sauter. |
| `origin` | string: `CH`, `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Seulement les sources de la Confédération (CH) ou de ce canton. |
| `sort` | string: `art`, `title`, `number`, `origin`, `date`, `status` |  | Trier selon ce champ ; sans indication, les plus récentes d'abord. Ce qui ne l'a pas vient en dernier. |
| `status` | string: `current`, `partly_outdated`, `past`, `future`, `unchecked` |  | Seulement les sources avec ce statut. |
| `text` | string |  | Mots du titre, du numéro, de l'origine, de la date, du thème ou de l'auteur. |
| `topic` | string |  | Uniquement les sources de ce thème : son code dans topics. |
| `year` | integer |  | Seulement les sources dont la date est dans cette année. |
