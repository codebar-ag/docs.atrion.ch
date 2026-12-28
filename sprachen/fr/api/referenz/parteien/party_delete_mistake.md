---
description: "atrion API party_delete_mistake (POST /parties/{id}/delete_mistake): Supprime définitivement une partie saisie par erreur : seulement tant qu'aucun mandat, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_delete_mistake

`POST /api/atrion/v1/parties/{id}/delete_mistake`

Supprime définitivement une partie saisie par erreur : seulement tant qu'aucun mandat, bail, garantie de loyer ou immeuble n'y renvoie, avec ses affiliations et l'adresse d'une communauté. Ce qui a été vrai une fois est archivé ou terminé à la place. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_delete_mistake` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `party.delete_mistake` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |
