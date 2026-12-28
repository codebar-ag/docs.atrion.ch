---
description: "atrion API lease_form_duty_check (POST /op/lease_form_duty.check): Indique si un bail de cet objet signé à un jour donné exige la formule officielle de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_check

`POST /api/atrion/v1/op/lease_form_duty.check`

Indique si un bail de cet objet signé à un jour donné exige la formule officielle de loyer initial (art. 270 al. 2 CO), et quelle formule est valable. Ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_form_duty_check` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_form_duty.check` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_signed` | date |  | Jour de la signature du bail ; par défaut aujourd'hui. C'est lui qui compte, pas le début. |
| `unit` | uuid | oui | Objet : son id. |
