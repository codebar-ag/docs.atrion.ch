---
description: "atrion API mandate_activate (POST /mandates/{id}/activate): Active un mandat en brouillon après avoir vérifié ses données de base (nom, adresse, début)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Active un mandat en brouillon après avoir vérifié ses données de base (nom, adresse, début). Renvoie toutes les données manquantes en une fois. Uniquement atrion Administrator et l'import.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_activate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `mandate.activate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
