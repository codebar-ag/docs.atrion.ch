---
description: "atrion API document_generate_many (POST /op/document.generate_many): Génère jusqu'à 20 documents en une fois, tous ou aucun, p. ex. le bail d'un appartement …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate_many

`POST /api/atrion/v1/op/document.generate_many`

Génère jusqu'à 20 documents en une fois, tous ou aucun, p. ex. le bail d'un appartement et celui de sa place de parc. Chaque enregistrement reçoit son propre document, comme avec document.generate.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_generate_many` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.generate_many` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `documents` | Liste de object | oui | Les documents, chacun avec son modèle et son enregistrement. |
