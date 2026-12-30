---
description: "atrion API opening_balance_create (POST /op/opening_balance.create): Saisit les soldes d'ouverture des locataires et propriétaires d'un mandat en une seule …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_create

`POST /api/atrion/v1/op/opening_balance.create`

Saisit les soldes d'ouverture des locataires et propriétaires d'un mandat en une seule écriture comptabilisée : chacun sur les créances 1100 avec son contact et son immeuble, les avoirs aussi, contre les bénéfices non distribués. Refusé tant que le mandat a des soldes d'ouverture non extournés. atrion ne facture pas encore les loyers.

| Propriété | Valeur |
|---|---|
| Outil MCP | `opening_balance_create` |
| Droit | account.group_account_user |
| Type | écriture |
| Opération | `opening_balance.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date | oui | Jour de référence : les soldes valent à la fin de ce jour, p. ex. 2026-12-31. La comptabilité doit être ouverte ce jour-là. |
| `lines` | Liste de object | oui | Les soldes, un par compte. |
| `mandate` | uuid | oui | Mandat : son id. |
| `total` | number |  | Total de contrôle en CHF : la somme des montants de toutes les lignes. S'il est indiqué, il doit correspondre, sinon rien n'est comptabilisé. |
