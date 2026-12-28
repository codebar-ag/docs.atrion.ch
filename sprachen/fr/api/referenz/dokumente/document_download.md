---
description: "atrion API document_download (POST /documents/{id}/download): Renvoie le fichier d'un document, la version actuelle ou celle générée par atrion, en base64."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_download

`POST /api/atrion/v1/documents/{id}/download`

Renvoie le fichier d'un document, la version actuelle ou celle générée par atrion, en base64. C'est le fichier classé, jamais un nouveau.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_download` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document.download` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `original` | boolean |  | True : le fichier tel qu'atrion l'a généré, même si un scan signé est la version actuelle. |
