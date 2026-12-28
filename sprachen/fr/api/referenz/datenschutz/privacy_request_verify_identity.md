---
description: "atrion API privacy_request_verify_identity (POST /privacy_requests/{id}/verify_identity): Enregistre comment l'identité de la personne a été vérifiée."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_verify_identity

`POST /api/atrion/v1/privacy_requests/{id}/verify_identity`

Enregistre comment l'identité de la personne a été vérifiée. Ce n'est qu'ensuite que les renseignements sont créés pour la demande et que la demande est clôturée.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_verify_identity` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `privacy_request.verify_identity` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Jour de la vérification ; par défaut aujourd'hui. |
| `identity_check` | string: `id_document`, `known`, `callback`, `login`, `other` | oui | Comment l'identité a été vérifiée. |
