---
description: "atrion API property_archive (POST /properties/{id}/archive): Archives a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_archive

`POST /api/atrion/v1/properties/{id}/archive`

Archives a property. It stays stored and can be restored; nothing is deleted.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `property.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
