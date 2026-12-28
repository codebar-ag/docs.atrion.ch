---
description: "atrion API document_add_signed (POST /documents/{id}/add_signed): Ajoute à un document généré le scan du document signé, avec la même référence."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_add_signed

`POST /api/atrion/v1/documents/{id}/add_signed`

Ajoute à un document généré le scan du document signé, avec la même référence. Il devient la version actuelle ; le fichier généré reste (document.download avec original).

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_add_signed` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.add_signed` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `content` | string | oui | Le scan en base64 : un PDF ou une image. |
| `name` | string | oui | Nom du fichier du scan avec son extension. |
