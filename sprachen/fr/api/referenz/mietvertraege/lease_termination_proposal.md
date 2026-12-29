---
description: "atrion API lease_termination_proposal (POST /leases/{id}/termination_proposal): Ce qu'il faut pour résilier un bail avant de saisir la résiliation : la …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_proposal

`POST /api/atrion/v1/leases/{id}/termination_proposal`

Ce qu'il faut pour résilier un bail avant de saisir la résiliation : la prochaine fin possible dès le jour de réception, le délai de congé, les termes et la durée minimale, ce que la loi exige, et les baux liés qui devraient prendre fin avec lui. N'enregistre rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_termination_proposal` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease.termination_proposal` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_received` | date |  | Jour de la réception ; en cas d'accord mutuel, le jour de l'accord. |
| `date_received_partner` | date |  | Logement de famille résilié par le bailleur : jour de réception par le conjoint ou partenaire (art. 266n CO). |
| `date_sent` | date |  | Jour de l'envoi ; le délai de congé court dès ce jour tant que date_received est ouvert. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | oui | Qui résilie. unknown seulement si le bail a déjà pris fin. |
