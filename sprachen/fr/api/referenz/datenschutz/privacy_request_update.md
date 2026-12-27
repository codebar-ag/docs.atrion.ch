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
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `kind` | string: `access`, `rectification`, `erasure` |  | Ce que demande la personne : des renseignements, ou la rectification ou l'effacement de données. |
| `contact` | Valeur : id ou code |  | Le contact qui fait la demande, une personne ou une entreprise. |
| `date_received` | date |  | Reçu le |
| `date_due` | date |  | 30 jours après la réception ; plus tard seulement si la personne en a été informée. |
| `responsible` | Valeur : id ou code |  | Reçoit l'activité à échéance. |
| `note` | string |  | Note |
