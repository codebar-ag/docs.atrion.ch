---
description: "atrion API contact_anonymise_preview (POST /contacts/{id}/anonymise_preview): Montre ce que l'anonymisation d'un contact viderait, ce qui reste et pourquoi, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise_preview

`POST /api/atrion/v1/contacts/{id}/anonymise_preview`

Montre ce que l'anonymisation d'un contact viderait, ce qui reste et pourquoi, et chaque raison qui l'empêche (bail en cours, conservation d'un mandat). Ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_anonymise_preview` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `contact.anonymise_preview` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
