---
description: "atrion API address_create (POST /addresses): Crée une adresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_create

`POST /api/atrion/v1/addresses`

Crée une adresse. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `address_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `address.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `address_block_manual` | boolean |  | Conserver le bloc d'adresse tel que saisi; il n'est plus généré. |
| `canton` | Valeur : id ou code |  | Statut |
| `care_of` | string |  | c/o |
| `city` | string |  | Localité |
| `contact` | Valeur : id ou code | oui | Contact ou contact d'adresse de la partie à laquelle appartient l'adresse. |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `date_end` | date |  | Valable jusqu'au |
| `date_start` | date |  | Valable dès |
| `house_number` | string |  | Maison |
| `house_number_suffix` | string |  | Par exemple a dans 12a. |
| `import_internal_key` | string |  | Clé d'import interne |
| `import_reference` | string |  | Ancien numéro |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Source d'import |
| `name` | string |  | Nom du destinataire s'il est différent. |
| `po_box` | string |  | Numéro de la case postale. |
| `po_box_only` | boolean |  | True pour une case postale sans numéro : la lettre indique seulement « Case postale ». Avec un numéro dans po_box, c'est lui qui compte. |
| `reported_date` | date |  | Date à laquelle le changement d'adresse a été annoncé. |
| `street` | string |  | Nom de rue |
| `street2` | string |  | Rue 2 |
| `type` | Valeur : id ou code (`correspondence`, `invoice`, `delivery`, `payout`, `other`) | oui | Enregistré dans le champ type d'Odoo, qu'Odoo utilise pour les adresses de facturation et de livraison. |
| `zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
