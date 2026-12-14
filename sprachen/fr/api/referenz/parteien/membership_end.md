---
description: "atrion API membership_end (POST /memberships/{id}/end): Met fin à une affiliation à une date avec un motif."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Met fin à une affiliation à une date avec un motif. L'affiliation reste dans l'historique.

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
