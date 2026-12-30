---
description: "atrion API document_target_delete (POST /document_targets/{id}/delete): Supprime définitivement un document requis de la liste ; les documents existants …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_delete

`POST /api/atrion/v1/document_targets/{id}/delete`

Supprime définitivement un document requis de la liste ; les documents existants restent. Pour le suspendre seulement, archivez-le. Seulement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_target_delete` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_target.delete` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |
