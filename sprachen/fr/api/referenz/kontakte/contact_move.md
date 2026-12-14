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
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Jour du déménagement ; par défaut aujourd'hui. L'ancienne adresse principale prend fin la veille. |
| `street` | string | oui | Rue. |
| `house_number` | string |  | Numéro de maison. |
| `house_number_suffix` | string |  | Complément, par exemple a. |
| `street2` | string |  | Deuxième ligne d'adresse. |
| `zip` | string | oui | NPA. |
| `city` | string | oui | Localité. |
| `canton` | integer |  | Id du canton (res.country.state). |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `care_of` | string |  | c/o. |
| `po_box` | string |  | Case postale. |
