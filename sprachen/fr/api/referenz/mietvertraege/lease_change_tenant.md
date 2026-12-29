---
description: "atrion API lease_change_tenant (POST /leases/{id}/change_tenant): Le bail actif passe à un autre locataire dès un jour donné, p. ex. d'un couple à l'une des …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_change_tenant

`POST /api/atrion/v1/leases/{id}/change_tenant`

Le bail actif passe à un autre locataire dès un jour donné, p. ex. d'un couple à l'une des deux personnes après une séparation. Le bail reste le même. Rejoindre ou quitter une communauté modifie les affiliations de la partie (membership.create, membership.end), pas le bail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_change_tenant` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.change_tenant` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date | oui | Premier jour du nouveau locataire ; l'ancien reste jusqu'à la veille. |
| `linked_leases` | Liste de uuid |  | Baux liés qui passent aussi au nouveau locataire : leurs ids ; par défaut tous ceux en cours. Un bail omis garde son locataire et n'est plus lié. |
| `reason` | string | oui | Pourquoi le locataire change, p. ex. séparation. |
| `tenant` | object | oui | Le nouveau locataire : exactement l'un de party (un existant par id ou les données d'un nouveau) et contact. |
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
