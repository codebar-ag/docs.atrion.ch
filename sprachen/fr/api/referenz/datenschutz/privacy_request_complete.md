---
description: "atrion API privacy_request_complete (POST /privacy_requests/{id}/complete): Clôture une demande une fois la réponse envoyée."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_complete

`POST /api/atrion/v1/privacy_requests/{id}/complete`

Clôture une demande une fois la réponse envoyée. Il faut une identité vérifiée et, selon le type, les renseignements créés à cet effet (contact.data_report avec request) ou le résultat : une rectification ou un effacement indique ce qui a été fait ; un effacement exige le contact anonymisé ou des données marquées comme contestées.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_complete` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `privacy_request.complete` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Jour de l'envoi de la réponse ; par défaut aujourd'hui. |
| `result` | string |  | Pour une rectification ou un effacement : ce qui a été fait et ce qui reste, pour quelle raison. |
| `sent_by` | string: `post`, `registered`, `email`, `portal`, `handed` | oui | Comment la réponse a été envoyée. |
