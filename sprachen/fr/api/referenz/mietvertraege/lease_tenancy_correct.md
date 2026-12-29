---
description: "atrion API lease_tenancy_correct (POST /lease_tenancies/{id}/correct): Corrige un locataire mal saisi dans un bail, avec une note obligatoire, aussi dans …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_tenancy_correct

`POST /api/atrion/v1/lease_tenancies/{id}/correct`

Corrige un locataire mal saisi dans un bail, avec une note obligatoire, aussi dans les baux liés. Pour un autre locataire dès un jour donné, utiliser lease.change_tenant.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_tenancy_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_tenancy.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `correction_note` | string | oui | Pourquoi la correction est faite. |
| `date_start` | date |  | Premier jour corrigé ; pas pour le premier locataire, qui commence avec le bail. |
| `reason` | string ou null |  | Motif corrigé ; null le supprime. |
| `tenant` | object |  | Le bon locataire, indiqué comme pour lease.change_tenant. |
| `tenant.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `tenant.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `tenant.contact.city` | string |  | Localité. |
| `tenant.contact.first_name` | string |  | Prénom d'une personne. |
| `tenant.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `tenant.contact.house_number` | string |  | Numéro de maison. |
| `tenant.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `tenant.contact.is_company` | boolean |  | True pour une entreprise. |
| `tenant.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `tenant.contact.last_name` | string |  | Nom de famille d'une personne. |
| `tenant.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `tenant.contact.street` | string |  | Rue. |
| `tenant.contact.zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
| `tenant.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `tenant.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `tenant.party.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `tenant.party.contact` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `tenant.party.date_start` | date ou null |  | Pour le type personne ou entreprise : le jour dès lequel elle est son propre membre ; null, aussi la valeur par défaut : personne ne le sait, cela vaut pour tous les jours. |
| `tenant.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `tenant.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `tenant.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `tenant.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `tenant.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
