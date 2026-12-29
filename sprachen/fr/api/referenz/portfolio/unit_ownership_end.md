---
description: "atrion API unit_ownership_end (POST /unit_ownerships/{id}/end): Change le propriétaire d'un objet en propriété par étages : termine la propriété à une date …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_end

`POST /api/atrion/v1/unit_ownerships/{id}/end`

Change le propriétaire d'un objet en propriété par étages : termine la propriété à une date avec un motif, éventuellement avec le successeur dès le lendemain. Elle reste dans l'historique ; les membres de la communauté des propriétaires par étages suivent.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_ownership_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit_ownership.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour de la propriété. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) | oui | Pourquoi cela se termine : id ou code, p. ex. vente ou décès. |
| `successor` | object |  | Acheteur ou héritiers, propriétaires dès le lendemain de date_end, dans la même étape. |
| `successor.owner` | object | oui | Qui est propriétaire dès le lendemain, indiqué comme pour unit_ownership.create. |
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
| `successor.owner.contact.zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
| `successor.owner.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `successor.owner.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `successor.owner.party.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `successor.owner.party.contact` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `successor.owner.party.date_start` | date ou null |  | Pour le type personne ou entreprise : le jour dès lequel elle est son propre membre ; null, aussi la valeur par défaut : personne ne le sait, cela vaut pour tous les jours. |
| `successor.owner.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `successor.owner.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `successor.owner.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `successor.owner.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `successor.owner.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `successor.owner_occupied` | boolean |  | Le nouveau propriétaire habite l'objet. |
| `successor.share` | object ou null |  | Part sous forme de fraction ; par défaut la part terminée. |
