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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour de l'affiliation. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) | oui | Pourquoi elle prend fin : id ou code de atrion.master.membership.end.reason. |
| `successor` | object |  | Qui reprend dès le lendemain de date_end. Nécessaire lorsque la partie passerait sinon sous son minimum : chaque partie garde au moins un membre, une communauté autant que son type le demande. |
| `successor.contact` | uuid | oui | Id du contact qui reprend. |
| `successor.role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Rôle : id ou code ; par défaut le rôle de l'affiliation terminée. |
| `successor.share` | object ou null |  | Part sous forme de fraction comme au registre foncier, p. ex. 1/3 ou 50/1000 ; au plus le tout, 1/1. |
