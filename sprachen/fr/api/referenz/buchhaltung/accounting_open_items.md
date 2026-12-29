---
description: "atrion API accounting_open_items (POST /op/accounting.open_items): Ce qui est ouvert aujourd'hui, par contact : créances ou dettes d'un mandat."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_open_items

`POST /api/atrion/v1/op/accounting.open_items`

Ce qui est ouvert aujourd'hui, par contact : créances ou dettes d'un mandat. Les postes individuels sont dans journal_item.search (reconciled false) et les factures dans journal_entry.search (payment_state).

| Propriété | Valeur |
|---|---|
| Outil MCP | `accounting_open_items` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `accounting.open_items` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `mandate` | uuid |  | Mandat ; sans indication, la comptabilité de la société de gérance. |
| `overdue` | boolean |  | True : uniquement ce qui était échu avant aujourd'hui. |
| `side` | string: `receivable`, `payable` | oui | receivable : ce que d'autres doivent, p. ex. locataires et propriétaires ; payable : ce qui est dû aux fournisseurs. |
