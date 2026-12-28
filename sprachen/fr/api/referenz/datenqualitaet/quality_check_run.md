---
description: "atrion API quality_check_run (POST /quality_checks/{id}/run): Exécute un contrôle des données, même désactivé."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_run

`POST /api/atrion/v1/quality_checks/{id}/run`

Exécute un contrôle des données, même désactivé. Ses constats se trouvent ensuite dans quality_finding.search ; une erreur reste dans last_error du contrôle. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_check_run` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `quality_check.run` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `background` | boolean |  | Exécuter dans les prochaines minutes ; d'ici là, run_requested est true. False : exécuter maintenant et répondre à la fin ; un contrôle qui interroge un registre en ligne s'exécute malgré tout en arrière-plan. |
