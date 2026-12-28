---
description: "atrion API document_text (POST /documents/{id}/text): Lit le texte d'un document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_text

`POST /api/atrion/v1/documents/{id}/text`

Lit le texte d'un document, p. ex. d'un PDF, par parties de 8000 caractères. document.search trouve le document, aussi par des mots de son texte.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_text` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document.text` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `offset` | integer |  | Où continuer : next_offset de la réponse précédente. |
