---
description: "atrion API party_update (PATCH /parties/{id}): Modifie des champs de la partie."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_update

`PATCH /api/atrion/v1/parties/{id}`

Modifie des champs de la partie. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `party.update` version 1 |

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
| `communications` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `bank_accounts` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `subtype` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Type de communauté : id ou code de atrion.master.community.type ; uniquement pour le type communauté. |
| `notification_channel` | Valeur : id ou code (`post`, `email`, `portal`) |  | Comment les lettres et les communications parviennent au contact. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Langue de correspondance. |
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
