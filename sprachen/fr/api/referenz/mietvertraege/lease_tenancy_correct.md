---
description: "atrion API lease_tenancy_correct (POST /lease_tenancies/{id}/correct): Corrige une partie locataire mal saisie dans un bail, avec une note obligatoire, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_tenancy_correct

`POST /api/atrion/v1/lease_tenancies/{id}/correct`

Corrige une partie locataire mal saisie dans un bail, avec une note obligatoire, aussi dans les baux liés. Pour une autre partie locataire dès un jour donné, utiliser lease.change_tenant. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_tenancy_correct` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `lease_tenancy.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `tenant` | object |  | La bonne partie locataire, indiquée comme pour lease.change_tenant. |
| `tenant.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `tenant.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `tenant.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `tenant.contact.first_name` | string |  | Prénom d'une personne. |
| `tenant.contact.last_name` | string |  | Nom de famille d'une personne. |
| `tenant.contact.is_company` | boolean |  | True pour une entreprise. |
| `tenant.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `tenant.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `tenant.contact.street` | string |  | Rue. |
| `tenant.contact.house_number` | string |  | Numéro de maison. |
| `tenant.contact.zip` | string |  | NPA. |
| `tenant.contact.city` | string |  | Localité. |
| `tenant.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `tenant.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `tenant.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `tenant.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `tenant.party.subtype` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `tenant.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `tenant.party.contact_id` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `tenant.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `tenant.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `tenant.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `date_start` | date |  | Premier jour corrigé ; pas pour la première partie locataire, qui commence avec le bail. |
| `reason` | string ou null |  | Motif corrigé ; null le supprime. |
| `correction_note` | string | oui | Pourquoi la correction est faite. |
