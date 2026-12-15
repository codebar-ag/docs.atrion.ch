---
description: "atrion API address_update (PATCH /addresses/{id}): Modifie des champs de l'adresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_update

`PATCH /api/atrion/v1/addresses/{id}`

Modifie des champs de l'adresse. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `address_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `address.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `type` | Valeur : id ou code (`correspondence`, `invoice`, `delivery`, `payout`, `other`) |  | Enregistré dans le champ type d'Odoo, qu'Odoo utilise pour les adresses de facturation et de livraison. |
| `name` | string |  | Nom du destinataire s'il est différent. |
| `street` | string |  | Nom de rue |
| `house_number` | string |  | Maison |
| `house_number_suffix` | string |  | Par exemple a dans 12a. |
| `street2` | string |  | Rue 2 |
| `zip` | string |  | NPA |
| `city` | string |  | Localité |
| `canton` | Valeur : id ou code |  | Statut |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | Numéro de la case postale. |
| `address_block_manual` | boolean |  | Conserver le bloc d'adresse tel que saisi; il n'est plus généré. |
| `date_start` | date |  | Valable dès |
| `date_end` | date |  | Valable jusqu'au |
| `reported_date` | date |  | Date à laquelle le changement d'adresse a été annoncé. |
