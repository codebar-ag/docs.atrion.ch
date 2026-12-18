---
description: "atrion API property_end (POST /properties/{id}/end): Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa propriété se terminent le même jour. L'archiver ensuite. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_end` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `property.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date | oui | Dernier jour de la gérance de l'immeuble. |
| `reason` | string | oui | Pourquoi cela se termine, p. ex. vente ou démolition. |
