---
description: "atrion API document_read_again (POST /documents/{id}/read_again): Relit le texte d'un document, en quelques minutes en arrière-plan, p. ex. après une panne …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_read_again

`POST /api/atrion/v1/documents/{id}/read_again`

Relit le texte d'un document, en quelques minutes en arrière-plan, p. ex. après une panne du fournisseur d'IA pour les scans ou l'activation de la reconnaissance des scans. D'ici là, le texte actuel reste. Refusé pour les fichiers dont atrion ne lit pas lui-même le texte, comme ceux de Word ou d'Excel.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_read_again` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.read_again` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
