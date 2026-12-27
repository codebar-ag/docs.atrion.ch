---
description: "atrion API lease_hand_over_initial_form (POST /leases/{id}/hand_over_initial_form): Enregistre le jour où les locataires ont reçu la formule officielle, au …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_hand_over_initial_form

`POST /api/atrion/v1/leases/{id}/hand_over_initial_form`

Enregistre le jour où les locataires ont reçu la formule officielle, au plus tard à la remise de l'objet. La formule doit être classée auprès du bail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_hand_over_initial_form` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.hand_over_initial_form` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date | oui | Jour où les locataires ont reçu la formule, pas dans le futur. |
