---
description: "atrion API lease_withdraw_termination (POST /leases/{id}/withdraw_termination): Retire la résiliation d'un bail encore en cours : le bail, son locataire et …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_withdraw_termination

`POST /api/atrion/v1/leases/{id}/withdraw_termination`

Retire la résiliation d'un bail encore en cours : le bail, son locataire et l'occupation de l'objet continuent comme avant. Refusé dès que l'objet est de nouveau loué. La résiliation retirée reste dans l'historique.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_withdraw_termination` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.withdraw_termination` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `reason` | string | oui | Pourquoi la résiliation est retirée. |
| `linked_leases` | Liste de uuid |  | Baux liés dont la résiliation est aussi retirée. |
