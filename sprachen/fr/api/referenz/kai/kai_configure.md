---
description: "atrion API kai_configure (POST /op/kai.configure): Modifie la configuration de Kai."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configure

`POST /api/atrion/v1/op/kai.configure`

Modifie la configuration de Kai. Ce qui manque reste inchangé. Seulement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_configure` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `kai.configure` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `access` | string: `user`, `admin` |  | Qui peut poser des questions. |
| `accounting` | boolean |  | Kai lit les factures, les paiements, les postes ouverts et les soldes. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` ou null |  | Les règles cantonales qui s'appliquent alors ; null : tout le pays. |
| `country` | string: `CH` |  | Le droit qui s'applique quand une question ne concerne aucun immeuble. Un canton d'un autre pays est retiré. |
| `documents` | boolean |  | Kai trouve et lit des documents. |
| `inbox` | boolean |  | Kai lit l'entrée et les messages sur les enregistrements. |
| `mcp` | boolean |  | Kai répond aussi par MCP. |
| `model` | string |  | Le modèle de chat avec lequel Kai répond, d'un fournisseur joignable et autorisé à recevoir des données personnelles. |
| `provider` | uuid |  | Fournisseur du modèle ; nécessaire seulement si plusieurs proposent un modèle de ce nom. |
| `records` | boolean |  | Kai consulte les données d'atrion avec les droits de la personne qui pose la question. |
| `sorting` | boolean |  | Le modèle trie les passages trouvés ; un appel de plus au fournisseur pour chaque question. |
| `web` | boolean |  | Kai cherche sur internet quand ses connaissances ne suffisent pas. |
