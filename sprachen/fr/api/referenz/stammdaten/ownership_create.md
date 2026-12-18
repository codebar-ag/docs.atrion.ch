---
description: "atrion API ownership_create (POST /ownerships): Creates a ownership."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_create

`POST /api/atrion/v1/ownerships`

Creates a ownership. With dry_run it only checks and returns all errors.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ownership_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `ownership.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_start` | date |  | Owner from; default today. |
| `import_date` | date-time |  | Importé le |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `is_lessor` | boolean |  | Lessor in the leases; at most one owner on every day. |
| `note` | string |  | Remarque. |
| `owner` | object | oui | Who owns: exactly one of party (an existing one by id or the data of a new person, company or community) and contact, which stands for its own person or company party (found or created). |
| `owner.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `owner.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `owner.contact.city` | string |  | Localité. |
| `owner.contact.first_name` | string |  | Prénom d'une personne. |
| `owner.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `owner.contact.house_number` | string |  | Numéro de maison. |
| `owner.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `owner.contact.is_company` | boolean |  | True pour une entreprise. |
| `owner.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `owner.contact.last_name` | string |  | Nom de famille d'une personne. |
| `owner.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `owner.contact.street` | string |  | Rue. |
| `owner.contact.zip` | string |  | NPA. |
| `owner.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `owner.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `owner.party.contact_id` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `owner.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `owner.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `owner.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `owner.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `owner.party.subtype` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `owner.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `property` | Valeur : id ou code | oui | Property owned: its id. |
| `share` | number | oui | Share as a fraction above 0 up to 1, e.g. 0.5; on every day the shares add up to at most 1. |
