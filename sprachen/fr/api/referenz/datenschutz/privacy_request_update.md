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
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `contact` | Valeur : id ou code |  | Le contact qui fait la demande, une personne ou une entreprise. |
| `date_due` | date |  | 30 jours après la réception ; plus tard seulement si la personne en a été informée. |
| `date_received` | date |  | Reçu le |
| `kind` | string: `access`, `rectification`, `erasure` |  | Ce que demande la personne : des renseignements, ou la rectification ou l'effacement de données. |
| `note` | string |  | Note |
| `reason` | string |  | Pourquoi les données de base changent. Obligatoire dès que l'enregistrement n'est plus un brouillon et que l'un de ces champs change : contact, date_received, kind. Conservé uniquement si l'un d'eux change. |
| `responsible` | Valeur : id ou code |  | Reçoit l'activité à échéance. |
