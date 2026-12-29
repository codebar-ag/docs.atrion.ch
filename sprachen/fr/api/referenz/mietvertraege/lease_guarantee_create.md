---
description: "atrion API lease_guarantee_create (POST /lease_guarantees): Crée un cautionnement d'un bail."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_create

`POST /api/atrion/v1/lease_guarantees`

Crée un cautionnement d'un bail. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_guarantee_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_guarantee.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `amount` | number |  | Jusqu'à quel montant en CHF ; 0 si aucun montant n'est convenu. |
| `date_end` | date |  | Dernier jour ; null tant qu'il est ouvert. |
| `date_start` | date |  | Premier jour ; par défaut le début du bail. |
| `end_reason` | Valeur : id ou code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) |  | Pourquoi il prend ou a pris fin : id ou code de atrion.master.guarantee.end.reason ; avec date_end, par défaut agreed. |
| `guarantor` | object | oui | Qui se porte caution : exactement l'un de party (un existant par id ou les données d'un nouveau) et contact, qui représente sa propre partie. Ni le locataire ni l'un de ses membres solidairement responsables. |
| `guarantor.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `guarantor.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `guarantor.contact.city` | string |  | Localité. |
| `guarantor.contact.first_name` | string |  | Prénom d'une personne. |
| `guarantor.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `guarantor.contact.house_number` | string |  | Numéro de maison. |
| `guarantor.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `guarantor.contact.is_company` | boolean |  | True pour une entreprise. |
| `guarantor.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `guarantor.contact.last_name` | string |  | Nom de famille d'une personne. |
| `guarantor.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `guarantor.contact.street` | string |  | Rue. |
| `guarantor.contact.zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
| `guarantor.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `guarantor.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `guarantor.party.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `guarantor.party.contact` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `guarantor.party.date_start` | date ou null |  | Pour le type personne ou entreprise : le jour dès lequel elle est son propre membre ; null, aussi la valeur par défaut : personne ne le sait, cela vaut pour tous les jours. |
| `guarantor.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `guarantor.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `guarantor.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `guarantor.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `guarantor.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `lease` | Valeur : id ou code | oui | Bail : son id. |
| `note` | string |  | Remarque. |
