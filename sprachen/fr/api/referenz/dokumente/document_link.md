---
description: "atrion API document_link (POST /documents/{id}/link): Lie un document à d'autres enregistrements de son mandat, p. ex. le règlement de maison d'un immeuble …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_link

`POST /api/atrion/v1/documents/{id}/link`

Lie un document à d'autres enregistrements de son mandat, p. ex. le règlement de maison d'un immeuble à un objet. Le fichier n'est pas copié ; son type de document doit être autorisé pour les enregistrements.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_link` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.link` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `links` | Liste de object | oui | Autres enregistrements du même mandat. |
