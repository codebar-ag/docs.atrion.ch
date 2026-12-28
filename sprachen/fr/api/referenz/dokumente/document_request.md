---
description: "atrion API document_request (POST /op/document.request): Demande un document manquant à un contact par e-mail."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_request

`POST /api/atrion/v1/op/document.request`

Demande un document manquant à un contact par e-mail. Le contact le dépose au moyen d'un lien ; il est ensuite classé dans l'enregistrement avec son type. atrion envoie un rappel avant la fin du délai.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_request` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.request` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `contact` | uuid | oui | Contact auquel la demande est envoyée par e-mail. |
| `days` | integer |  | Jours jusqu'au délai ; par défaut 14. |
| `message` | string |  | Une note dans l'e-mail ; le HTML simple est conservé. |
| `name` | string |  | Comment l'e-mail nomme le document ; par défaut : son type et l'enregistrement. |
| `record` | object | oui | Le mandat, l'immeuble ou l'objet auquel manque le document. |
| `record.id` | uuid | oui | Id de l'enregistrement. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | oui | Type d'enregistrement. |
| `type` | Valeur : id ou code | oui | Type de document, l'un de ceux de document.missing. |
