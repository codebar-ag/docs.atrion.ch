---
description: "atrion API privacy_request_update (PATCH /privacy_requests/{id}): Modifie des champs de la demande de protection des données."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_update

`PATCH /api/atrion/v1/privacy_requests/{id}`

Modifie des champs de la demande de protection des données. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_update` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `privacy_request.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `contact` | Valeur : id ou code |  | Le contact qui fait la demande, une personne ou une entreprise. |
| `date_due` | date |  | 30 jours après la réception ; plus tard seulement si la personne en a été informée. |
| `date_received` | date |  | Reçu le |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `kind` | string: `access`, `rectification`, `erasure` |  | Ce que demande la personne : des renseignements, ou la rectification ou l'effacement de données. |
| `note` | string |  | Note |
| `reason` | string |  | Pourquoi les données de base changent. Obligatoire dès que l'enregistrement n'est plus un brouillon et que l'un de ces champs change : contact, date_received, kind. Conservé uniquement si l'un d'eux change. |
| `responsible` | Valeur : id ou code |  | Reçoit l'activité à échéance. |
