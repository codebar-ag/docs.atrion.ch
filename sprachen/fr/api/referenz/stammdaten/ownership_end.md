---
description: "atrion API ownership_end (POST /ownerships/{id}/end): Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_end

`POST /api/atrion/v1/ownerships/{id}/end`

Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. It stays in the history.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ownership_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `ownership.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Last day of the ownership. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) | oui | Why it ends: id or code, e.g. sale or death. |
| `successor` | object |  | Buyer or heirs, owners from the day after date_end, in the same step. |
| `successor.is_lessor` | boolean |  | Lessor; default as the ended ownership. |
| `successor.owner` | object | oui | Who owns from the next day, given as for ownership.create. |
| `successor.owner.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `successor.owner.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `successor.owner.contact.city` | string |  | Localité. |
| `successor.owner.contact.first_name` | string |  | Prénom d'une personne. |
| `successor.owner.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `successor.owner.contact.house_number` | string |  | Numéro de maison. |
| `successor.owner.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `successor.owner.contact.is_company` | boolean |  | True pour une entreprise. |
| `successor.owner.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `successor.owner.contact.last_name` | string |  | Nom de famille d'une personne. |
| `successor.owner.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `successor.owner.contact.street` | string |  | Rue. |
| `successor.owner.contact.zip` | string |  | NPA. |
| `successor.owner.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `successor.owner.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `successor.owner.party.contact_id` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `successor.owner.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `successor.owner.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `successor.owner.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `successor.owner.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `successor.owner.party.subtype` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `successor.owner.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `successor.share` | number ou null |  | Share; default the ended share. |
