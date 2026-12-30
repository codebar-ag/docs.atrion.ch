---
description: "atrion API lease_deposit_create (POST /lease_deposits): Crée une garantie de loyer."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_create

`POST /api/atrion/v1/lease_deposits`

Crée une garantie de loyer. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deposit_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_deposit.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `account_number` | string |  | IBAN ou numéro de compte ; un IBAN est vérifié. |
| `amount_agreed` | number | oui | Montant convenu en CHF, supérieur à 0. Pour un logement, toutes les garanties non encore libérées font ensemble au plus trois loyers bruts des baux couverts (art. 257e al. 2 CO) ; davantage est refusé sans over_limit_reason. Les parts sociales ne comptent pas. |
| `amount_paid` | number |  | Montant fourni jusqu'ici en CHF, au plus le montant convenu. Saisir un nouveau paiement avec lease_deposit.pay. |
| `covered_leases` | Liste de Valeur : id ou code |  | Baux liés à celui-ci que la garantie couvre aussi, p. ex. celui de la place de parc : leurs ids. |
| `date_paid` | date |  | Jour du dernier paiement ou de la garantie ; null si amount_paid a été fourni un jour que personne ne connaît, p. ex. pour une garantie reprise. Saisir un nouveau paiement avec lease_deposit.pay. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `institution` | Valeur : id ou code |  | Banque ou assurance, une partie : son id. |
| `lease` | Valeur : id ou code | oui | Bail : son id. La garantie se trouve sur le bail principal, jamais sur un bail qui lui est lié. |
| `note` | string |  | Note interne. |
| `over_limit_reason` | string |  | Pourquoi la garantie d'un logement dépasse le maximum, p. ex. en vertu d'un accord antérieur ou reprise avec l'immeuble. Avec ce motif, une telle garantie est enregistrée ; chaque garantie ajoutée ou modifiée au-dessus du maximum a besoin du sien. Jamais pour un nouvel accord. |
| `policy_number` | string |  | Numéro de la police ou de la garantie. |
| `type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` | oui | Type : cash (espèces), account (compte de garantie), guarantee (garantie bancaire), insurance (assurance de garantie) ou share (part sociale d'une coopérative d'habitation : capital de la coopérative, pas une sûreté). L'argent ou les papiers-valeurs doivent être déposés auprès d'une banque au nom du locataire (art. 257e al. 1 CO), aussi une garantie en espèces. |
