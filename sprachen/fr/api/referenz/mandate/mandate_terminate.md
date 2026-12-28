---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Résilie un mandat actif : il reste actif jusqu'à date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Résilie un mandat actif : il reste actif jusqu'à date_end. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_terminate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `mandate.terminate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour de la gérance. |
| `termination_date` | date | oui | Jour où la résiliation a été donnée. |
| `termination_reason` | Valeur : id ou code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | oui | Pourquoi le mandat prend fin : id ou code ; unknown pour les anciennes données importées. |
