---
description: "atrion API lease_guarantee_end (POST /lease_guarantees/{id}/end): Met fin à un cautionnement à un jour donné."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_end

`POST /api/atrion/v1/lease_guarantees/{id}/end`

Met fin à un cautionnement à un jour donné. Il reste dans l'historique du bail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_guarantee_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_guarantee.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour du cautionnement. |
