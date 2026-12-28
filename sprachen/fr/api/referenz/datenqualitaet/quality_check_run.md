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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `background` | boolean |  | S'exécute dans les prochaines minutes ; run_requested est true jusque-là. False : s'exécute tout de suite et répond à la fin, ce qui peut prendre des minutes si le contrôle interroge un registre en ligne. |
