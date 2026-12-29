---
description: "atrion API quality_finding_reopen (POST /quality_findings/{id}/reopen): Rend de nouveau actif un constat écarté."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_reopen

`POST /api/atrion/v1/quality_findings/{id}/reopen`

Rend de nouveau actif un constat écarté.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_finding_reopen` |
| Droit | atrion User |
| Type | écriture |
| Opération | `quality_finding.reopen` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
