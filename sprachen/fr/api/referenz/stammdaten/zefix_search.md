---
description: "atrion API zefix_search (POST /op/zefix.search): Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_search

`POST /api/atrion/v1/op/zefix.search`

Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou IDE. Utilise l'accès défini dans atrion ; ne modifie rien. Pour mettre à jour une entreprise à partir d'une entrée, utiliser contact.update_from_zefix.

| Propriété | Valeur |
|---|---|
| Outil MCP | `zefix_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `zefix.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `active_only` | boolean |  | Uniquement les entrées non supprimées. |
| `query` | string | oui | Nom (au moins trois caractères, le début du nom) ou IDE (CHE-123.456.789). |
