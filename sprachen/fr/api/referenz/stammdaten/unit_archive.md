---
description: "atrion API unit_archive (POST /units/{id}/archive): Supprime un objet à partir d'un jour avec un motif et l'archive : son occupation se termine la veille et …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Supprime un objet à partir d'un jour avec un motif et l'archive : son occupation se termine la veille et son statut est supprimé. Rien n'est supprimé. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `unit.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Premier jour où l'objet n'existe plus, aujourd'hui ou avant ; par défaut aujourd'hui. Son occupation se termine la veille. |
| `reason` | string | oui | Pourquoi, p. ex. réuni avec 12/102. |
