---
description: "atrion API accounting_balances (POST /op/accounting.balances): Le solde de chaque compte d'un mandat à une date, avec débit et crédit d'une période ; seules …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_balances

`POST /api/atrion/v1/op/accounting.balances`

Le solde de chaque compte d'un mandat à une date, avec débit et crédit d'une période ; seules les écritures comptabilisées comptent.

| Propriété | Valeur |
|---|---|
| Outil MCP | `accounting_balances` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `accounting.balances` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_from` | date |  | Premier jour de la période ; pour les produits et charges, le premier jour de l'exercice. Sans indication, tout depuis le début. |
| `date_to` | date |  | Dernier jour de la période ; par défaut aujourd'hui. |
| `mandate` | uuid |  | Mandat ; sans indication, la comptabilité de la société de gérance. |
