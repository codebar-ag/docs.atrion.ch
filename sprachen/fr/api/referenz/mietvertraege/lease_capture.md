---
description: "atrion API lease_capture (POST /op/lease.capture): Saisit un bail en une fois : un bail par objet, lié au premier, avec son premier loyer, l'option TVA et …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_capture

`POST /api/atrion/v1/op/lease.capture`

Saisit un bail en une fois : un bail par objet, lié au premier, avec son premier loyer, l'option TVA et les cautionnements, le locataire et la garantie de loyer. Tout ou rien est enregistré ; avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs avec leur emplacement, p. ex. leases[1].date_start. Un objet loué au début est refusé, avec l'indication du bail en cours. Avec les ids de baux en brouillon, la saisie se poursuit : les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_capture` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.capture` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `activate` | boolean |  | Activer les baux tout de suite ; false : ils restent en brouillon. |
| `deposit` | object |  | La garantie de loyer, avec les champs de lease_deposit.create ; une nouvelle exige type et amount_agreed. Elle se trouve sur le premier bail ; s'il en a déjà une non libérée, celle-ci est modifiée et ce qui est omis reste inchangé. |
| `deposit.account_number` | string |  | IBAN ou numéro de compte ; un IBAN est vérifié. |
| `deposit.amount_agreed` | number |  | Montant convenu en CHF, supérieur à 0. Pour un logement, toutes les garanties non encore libérées font ensemble au plus trois loyers bruts des baux couverts (art. 257e al. 2 CO) ; davantage est refusé sans over_limit_reason. Les parts sociales ne comptent pas. |
| `deposit.amount_paid` | number |  | Montant fourni jusqu'ici en CHF, au plus le montant convenu. Saisir un nouveau paiement avec lease_deposit.pay. |
| `deposit.covers_linked` | boolean |  | Si elle couvre aussi les autres baux indiqués ici ; par défaut true pour une nouvelle garantie. |
| `deposit.date_paid` | date |  | Jour du dernier paiement ou de la garantie ; null si amount_paid a été fourni un jour que personne ne connaît, p. ex. pour une garantie reprise. Saisir un nouveau paiement avec lease_deposit.pay. |
| `deposit.import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `deposit.import_reference` | string |  | Numéro visible dans l'ancien système. |
| `deposit.import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `deposit.institution` | Valeur : id ou code |  | Banque ou assurance, une partie : son id. |
| `deposit.note` | string |  | Note interne. |
| `deposit.over_limit_reason` | string |  | Pourquoi la garantie d'un logement dépasse le maximum, p. ex. en vertu d'un accord antérieur ou reprise avec l'immeuble. Avec ce motif, une telle garantie est enregistrée ; chaque garantie ajoutée ou modifiée au-dessus du maximum a besoin du sien. Jamais pour un nouvel accord. |
| `deposit.policy_number` | string |  | Numéro de la police ou de la garantie. |
| `deposit.reason` | string |  | Pourquoi les données de base changent. Obligatoire dès que l'enregistrement n'est plus un brouillon et que l'un de ces champs change : amount_agreed, amount_paid, date_paid, type. Conservé uniquement si l'un d'eux change. |
| `deposit.type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Type : cash (espèces), account (compte de garantie), guarantee (garantie bancaire), insurance (assurance de garantie) ou share (part sociale d'une coopérative d'habitation : capital de la coopérative, pas une sûreté). L'argent ou les papiers-valeurs doivent être déposés auprès d'une banque au nom du locataire (art. 257e al. 1 CO), aussi une garantie en espèces. |
| `leases` | Liste de object | oui | Les baux, un par objet : d'abord le bail principal, p. ex. de l'appartement, puis ceux qui en font partie, p. ex. de la place de parc. |
| `tenant` | object |  | L'unique locataire de tous ces baux : exactement l'un de party, contact et contacts. Peut être omise tant qu'ils sont en brouillon. |
| `tenant.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type de communauté de plusieurs contacts : id ou code, p. ex. couple, cohabitation ou flatshare. |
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
| `tenant.contacts` | Liste de object |  | Les personnes qui louent ensemble, existantes ou nouvelles. Une seule compte pour elle-même ; deux ou plus deviennent une communauté du type community_type, ou celle qu'elles forment déjà. |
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
