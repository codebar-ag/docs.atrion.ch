---
description: "atrion API lease_activate (POST /leases/{id}/activate): Active un bail en brouillon avec les baux liés encore en brouillon, tous ou aucun."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_activate

`POST /api/atrion/v1/leases/{id}/activate`

Active un bail en brouillon avec les baux liés encore en brouillon, tous ou aucun. Renvoie en une fois tout ce qui manque. Un bail déjà terminé se saisit avec lease.terminate.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_activate` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.activate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
