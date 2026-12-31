---
description: "atrion API contact_set_dispute_note (POST /contacts/{id}/set_dispute_note): Marque des données d'un contact comme contestées ; null supprime le marquage."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_set_dispute_note

`POST /api/atrion/v1/contacts/{id}/set_dispute_note`

Marque des données d'un contact comme contestées ; null supprime le marquage. C'est la mention du caractère litigieux de l'art. 32 al. 3 LPD, pour des données dont l'exactitude ne peut être prouvée, ou qui doivent être conservées bien que la personne en demande l'effacement.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_set_dispute_note` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `contact.set_dispute_note` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `note` | string ou null | oui | Ce que la personne conteste ; null supprime le marquage. |
