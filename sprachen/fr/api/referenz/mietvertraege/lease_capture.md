---
description: "atrion API lease_capture (POST /op/lease.capture): Saisit un bail en une fois : un bail par objet, lié au premier, avec son premier loyer, l'option TVA et …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_capture

`POST /api/atrion/v1/op/lease.capture`

Saisit un bail en une fois : un bail par objet, lié au premier, avec son premier loyer, l'option TVA et les cautionnements, la partie locataire et la garantie de loyer. Tout ou rien est enregistré ; avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs avec leur emplacement, p. ex. leases[1].date_start. Un objet loué au début est refusé, avec l'indication du bail en cours. Avec les ids de baux en brouillon, la saisie se poursuit : les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_capture` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.capture` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `leases` | Liste de object | oui | Les baux, un par objet : d'abord le bail principal, p. ex. de l'appartement, puis ceux qui en font partie, p. ex. de la place de parc. |
| `tenant` | object |  | L'unique partie locataire de tous ces baux : exactement l'un de party, contact et contacts. Peut être omise tant qu'ils sont en brouillon. |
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
| `tenant.contacts` | Liste de object |  | Les personnes qui louent ensemble, existantes ou nouvelles. Une seule compte pour elle-même ; deux ou plus deviennent une communauté du type community_type, ou celle qu'elles forment déjà. |
| `tenant.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type de communauté de plusieurs contacts : id ou code, p. ex. couple, cohabitation ou flatshare. |
| `deposit` | object |  | La garantie de loyer, avec les champs de lease_deposit.create ; une nouvelle exige type et amount_agreed. Elle se trouve sur le premier bail ; s'il en a déjà une non libérée, celle-ci est modifiée et ce qui est omis reste inchangé. |
| `deposit.type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Type : cash (espèces), account (compte de garantie), guarantee (garantie bancaire), insurance (assurance de garantie) ou share (part sociale d'une coopérative d'habitation : capital de la coopérative, pas une sûreté). L'argent ou les papiers-valeurs doivent être déposés auprès d'une banque au nom du locataire (art. 257e al. 1 CO), aussi une garantie en espèces. |
| `deposit.amount_agreed` | number |  | Montant convenu en CHF, supérieur à 0. Pour les habitations, toutes les garanties non encore libérées s'élèvent ensemble à trois loyers bruts au plus des baux couverts (art. 257e al. 2 CO) ; un montant supérieur est refusé. Les parts sociales ne comptent pas. |
| `deposit.date_paid` | date |  | Jour du dernier paiement ou de la garantie. Saisir un nouveau paiement avec lease_deposit.pay. |
| `deposit.amount_paid` | number |  | Montant fourni jusqu'ici en CHF, au plus le montant convenu. Saisir un nouveau paiement avec lease_deposit.pay. |
| `deposit.institution` | Valeur : id ou code |  | Banque ou assurance, une partie : son id. |
| `deposit.account_number` | string |  | IBAN ou numéro de compte ; un IBAN est vérifié. |
| `deposit.policy_number` | string |  | Numéro de la police ou de la garantie. |
| `deposit.note` | string |  | Note interne. |
| `deposit.import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `deposit.import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `deposit.import_reference` | string |  | Numéro visible dans l'ancien système. |
| `deposit.covers_linked` | boolean |  | Si elle couvre aussi les autres baux indiqués ici ; par défaut true pour une nouvelle garantie. |
| `activate` | boolean |  | Activer les baux tout de suite ; false : ils restent en brouillon. |
