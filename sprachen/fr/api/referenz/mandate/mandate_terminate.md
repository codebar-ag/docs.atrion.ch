---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Résilie un mandat actif : il reste actif jusqu'à date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Résilie un mandat actif : il reste actif jusqu'à date_end. Uniquement atrion Administrator et l'import.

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
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `termination_date` | date | oui | Jour où la résiliation a été donnée. |
| `date_end` | date | oui | Dernier jour de la gérance. |
| `termination_reason` | Valeur : id ou code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | oui | Pourquoi le mandat prend fin : id ou code ; unknown pour les anciennes données importées. |
