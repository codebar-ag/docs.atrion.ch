---
description: "atrion API quality_finding_apply (POST /quality_findings/{id}/apply): Reprend la proposition d'un constat dont le next_step est apply, par l'opération …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_apply

`POST /api/atrion/v1/quality_findings/{id}/apply`

Reprend la proposition d'un constat dont le next_step est apply, par l'opération qu'une personne utiliserait (p. ex. contact.update), et clôt le constat. Un constat qui demande un choix ou un travail manuel est refusé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_finding_apply` |
| Droit | atrion User |
| Type | écriture |
| Opération | `quality_finding.apply` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
