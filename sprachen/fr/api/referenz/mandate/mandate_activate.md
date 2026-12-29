---
description: "atrion API mandate_activate (POST /mandates/{id}/activate): Active un mandat en brouillon après avoir vérifié ses données de base (nom, adresse, début)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Active un mandat en brouillon après avoir vérifié ses données de base (nom, adresse, début). Renvoie toutes les données manquantes en une fois. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_activate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `mandate.activate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
