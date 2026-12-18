---
description: "atrion API building_archive (POST /buildings/{id}/archive): Archive un bâtiment."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_archive

`POST /api/atrion/v1/buildings/{id}/archive`

Archive un bâtiment. L'enregistrement reste stocké et peut être restauré ; rien n'est supprimé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `building_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `building.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
