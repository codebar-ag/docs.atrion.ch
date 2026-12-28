---
description: "atrion API privacy_request_create (POST /privacy_requests): Crée une demande de protection des données."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_create

`POST /api/atrion/v1/privacy_requests`

Crée une demande de protection des données. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_create` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `privacy_request.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `contact` | Valeur : id ou code | oui | Le contact qui fait la demande, une personne ou une entreprise. |
| `date_due` | date |  | 30 jours après la réception ; plus tard seulement si la personne en a été informée. |
| `date_received` | date |  | Reçu le |
| `kind` | string: `access`, `rectification`, `erasure` |  | Ce que demande la personne : des renseignements, ou la rectification ou l'effacement de données. |
| `note` | string |  | Note |
| `responsible` | Valeur : id ou code |  | Reçoit l'activité à échéance. |
