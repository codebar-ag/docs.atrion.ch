---
description: "atrion API contact_move (POST /contacts/{id}/move): Déménage un contact vers une nouvelle adresse principale à partir d'une date."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Déménage un contact vers une nouvelle adresse principale à partir d'une date. L'ancienne adresse principale reste comme adresse terminée ; l'historique est ainsi conservé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_move` |
| Droit | atrion User |
| Type | écriture |
| Opération | `contact.move` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `canton` | Valeur : id ou code |  | Canton : son id ou son sigle, p. ex. ZH. |
| `care_of` | string |  | c/o. |
| `city` | string | oui | Localité. |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `date` | date |  | Jour du déménagement ; par défaut aujourd'hui. L'ancienne adresse principale prend fin la veille. |
| `house_number` | string |  | Numéro de maison. |
| `house_number_suffix` | string |  | Complément, par exemple a. |
| `po_box` | string |  | Numéro de la case postale. |
| `po_box_only` | boolean |  | True pour une case postale sans numéro : la lettre indique seulement « Case postale ». Avec un numéro dans po_box, c'est lui qui compte. |
| `street` | string |  | Rue ; elle ne peut manquer qu'avec une case postale. |
| `street2` | string |  | Deuxième ligne d'adresse. |
| `zip` | string | oui | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
