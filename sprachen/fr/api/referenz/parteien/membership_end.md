---
description: "atrion API membership_end (POST /memberships/{id}/end): Termine une affiliation à une date avec un motif, éventuellement avec un successeur."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Termine une affiliation à une date avec un motif, éventuellement avec un successeur. L'affiliation reste dans l'historique.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `membership.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour de l'affiliation. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) | oui | Pourquoi elle prend fin : id ou code de atrion.master.membership.end.reason. |
| `successor` | object |  | Qui reprend dès le lendemain de date_end. Nécessaire lorsque la partie passerait sinon sous son minimum : chaque partie garde au moins un membre, une communauté autant que son type le demande. |
| `successor.contact_id` | uuid | oui | Id du contact qui reprend. |
| `successor.role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Rôle : id ou code ; par défaut le rôle de l'affiliation terminée. |
| `successor.share` | number ou null |  | Part de 0 à 1. |
