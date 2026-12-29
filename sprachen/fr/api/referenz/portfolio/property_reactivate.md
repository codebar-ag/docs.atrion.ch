---
description: "atrion API property_reactivate (POST /properties/{id}/reactivate): Annule la fin d'un immeuble non archivé, même une fin à venir : il est en brouillon ou …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_reactivate

`POST /api/atrion/v1/properties/{id}/reactivate`

Annule la fin d'un immeuble non archivé, même une fin à venir : il est en brouillon ou actif comme avant, avec sa propriété, son occupation et ses loyers théoriques, et les baux remis continuent comme avant. Son mandat doit être actif. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_reactivate` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `property.reactivate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
