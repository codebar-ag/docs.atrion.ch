---
description: "atrion API property_activate (POST /properties/{id}/activate): Activates a property in draft: its mandate is active and its address complete."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_activate

`POST /api/atrion/v1/properties/{id}/activate`

Activates a property in draft: its mandate is active and its address complete. Returns all missing data at once. Only atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_activate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `property.activate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
