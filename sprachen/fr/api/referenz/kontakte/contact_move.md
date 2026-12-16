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
| `canton` | integer |  | Id du canton (res.country.state). |
| `care_of` | string |  | c/o. |
| `city` | string | oui | Localité. |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `date` | date |  | Jour du déménagement ; par défaut aujourd'hui. L'ancienne adresse principale prend fin la veille. |
| `house_number` | string |  | Numéro de maison. |
| `house_number_suffix` | string |  | Complément, par exemple a. |
| `po_box` | string |  | Case postale. |
| `street` | string | oui | Rue. |
| `street2` | string |  | Deuxième ligne d'adresse. |
| `zip` | string | oui | NPA. |
