---
description: "atrion API lease_deposit_reopen (POST /lease_deposits/{id}/reopen): Annule la libération d'une garantie saisie par erreur, avec un motif."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_reopen

`POST /api/atrion/v1/lease_deposits/{id}/reopen`

Annule la libération d'une garantie saisie par erreur, avec un motif.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deposit_reopen` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_deposit.reopen` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `reason` | string | oui | Pourquoi la libération est annulée. |
