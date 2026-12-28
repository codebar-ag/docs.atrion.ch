---
description: "atrion API privacy_request_refuse (POST /privacy_requests/{id}/refuse): Refuse une demande ouverte avec un motif, par exemple sans preuve de l'identité."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_refuse

`POST /api/atrion/v1/privacy_requests/{id}/refuse`

Refuse une demande ouverte avec un motif, par exemple sans preuve de l'identité. Le motif doit être communiqué à la personne (art. 26 LPD).

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_refuse` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `privacy_request.refuse` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `reason` | string | oui | Pourquoi la demande est refusée. |
