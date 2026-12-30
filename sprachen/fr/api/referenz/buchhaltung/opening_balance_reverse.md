---
description: "atrion API opening_balance_reverse (POST /journal_entries/{id}/reverse): Extourne les soldes d'ouverture d'un mandat, seule façon de les corriger, et …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_reverse

`POST /api/atrion/v1/journal_entries/{id}/reverse`

Extourne les soldes d'ouverture d'un mandat, seule façon de les corriger, et renvoie l'extourne ; les deux écritures restent. Ce qui était compensé avec eux est de nouveau ouvert. Ensuite, les bons peuvent être saisis.

| Propriété | Valeur |
|---|---|
| Outil MCP | `opening_balance_reverse` |
| Droit | account.group_account_user |
| Type | écriture |
| Opération | `opening_balance.reverse` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Jour de l'extourne ; par défaut le jour de l'écriture, jamais avant. |
| `reason` | string | oui | Pourquoi les soldes étaient faux. |
