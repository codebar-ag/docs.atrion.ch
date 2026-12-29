---
description: "atrion API document_unlink (POST /documents/{id}/unlink): Supprime des liens d'un document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_unlink

`POST /api/atrion/v1/documents/{id}/unlink`

Supprime des liens d'un document. Il garde au moins un enregistrement, et un de son mandat ; le document lui-même reste.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_unlink` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.unlink` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `links` | Liste de object | oui | Enregistrements auxquels le document n'appartient plus. |
