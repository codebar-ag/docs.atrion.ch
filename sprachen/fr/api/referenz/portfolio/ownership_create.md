---
description: "atrion API ownership_create (POST /ownerships): Crée une propriété."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_create

`POST /api/atrion/v1/ownerships`

Crée une propriété. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ownership_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `ownership.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_start` | date |  | Propriétaire dès ; par défaut aujourd'hui. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `is_lessor` | boolean |  | Bailleur dans les baux ; au plus un propriétaire chaque jour. |
| `note` | string |  | Remarque. |
| `owner` | object | oui | Qui est propriétaire : exactement l'un de party (une partie existante par son id ou les données d'une nouvelle personne, entreprise ou communauté) et contact, qui représente sa propre partie personne ou entreprise (trouvée ou créée). |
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
| `owner.contact.zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
| `owner.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `owner.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `owner.party.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `owner.party.contact` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `owner.party.date_start` | date ou null |  | Pour le type personne ou entreprise : le jour dès lequel elle est son propre membre ; null, aussi la valeur par défaut : personne ne le sait, cela vaut pour tous les jours. |
| `owner.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `owner.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `owner.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `owner.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `owner.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `property` | Valeur : id ou code | oui | Immeuble détenu : son id. |
| `share` | object | oui | Part sous forme de fraction comme au registre foncier, p. ex. 1/3 ; chaque jour, le total des parts ne dépasse pas le tout. |
| `share.denominator` | integer | oui | Nombre du bas, p. ex. 3. |
| `share.numerator` | integer | oui | Nombre du haut, p. ex. 1. |
