---
description: "atrion API lease_deposit_pay (POST /lease_deposits/{id}/pay): Enregistre que la partie locataire a fourni la garantie ou une partie : un paiement, la …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_pay

`POST /api/atrion/v1/lease_deposits/{id}/pay`

Enregistre que la partie locataire a fourni la garantie ou une partie : un paiement, la garantie bancaire ou la police. Le statut suit : partly_paid ou paid.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deposit_pay` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_deposit.pay` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Jour du paiement ; par défaut aujourd'hui, jamais dans le futur. |
| `amount` | number | oui | Ce paiement en CHF, supérieur à 0 ; il s'ajoute à ce qui a déjà été fourni. |
