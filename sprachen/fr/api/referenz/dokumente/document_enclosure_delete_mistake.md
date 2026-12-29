---
description: "atrion API document_enclosure_delete_mistake (POST /document_enclosures/{id}/delete_mistake): Supprime définitivement une annexe saisie par erreur : …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_delete_mistake

`POST /api/atrion/v1/document_enclosures/{id}/delete_mistake`

Supprime définitivement une annexe saisie par erreur : seulement tant qu'aucun modèle ne l'utilise. Ce qui a été vrai une fois est archivé ou terminé à la place. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_enclosure_delete_mistake` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_enclosure.delete_mistake` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |
