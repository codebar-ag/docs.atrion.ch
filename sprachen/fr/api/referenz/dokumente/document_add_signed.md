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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `content` | string | oui | Le scan en base64 : un PDF ou une image. |
| `name` | string | oui | Nom du fichier du scan avec son extension. |
