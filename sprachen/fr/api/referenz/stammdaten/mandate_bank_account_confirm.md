---
description: "atrion API mandate_bank_account_confirm (POST /mandate_bank_accounts/{id}/confirm): Confirme comme authentique un compte d'un mandat, afin qu'Odoo …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_confirm

`POST /api/atrion/v1/mandate_bank_accounts/{id}/confirm`

Confirme comme authentique un compte d'un mandat, afin qu'Odoo comptabilise des factures avec ce compte : comparez d'abord l'IBAN avec un document de la banque et indiquez celui que vous avez comparé. Refusé si le compte a un autre IBAN, pour un compte à un autre nom et pour un compte qui n'est plus utilisé. Requiert le rôle atrion Administrator ou le droit « Valider le compte bancaire ».

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_bank_account_confirm` |
| Droit | account.group_validate_bank_account |
| Type | écriture |
| Opération | `mandate_bank_account.confirm` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `iban` | string | oui | L'IBAN comparé avec le document de la banque, avec ou sans espaces. |
