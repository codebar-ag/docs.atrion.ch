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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `bank_accounts` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `canton` | Valeur : id ou code |  | Statut |
| `care_of` | string |  | c/o |
| `city` | string |  | Localité |
| `communications` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type de communauté : id ou code de atrion.master.community.type ; uniquement pour le type communauté. |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `decedent` | Valeur : id ou code |  | Pour une communauté héréditaire : la personne décédée (contact) ; la communauté porte son nom. |
| `email` | string |  | Adresse e-mail principale du contact d'adresse, enregistrée en minuscules ; les autres dans communications. |
| `house_number` | string |  | Maison |
| `house_number_suffix` | string |  | Par exemple a dans 12a. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Langue de correspondance. |
| `name` | string |  | Nom. Une communauté de tout type peut en recevoir un : il reste lorsque les membres ou les adresses changent. S'il manque ou vaut null, le nom est formé du type et des membres actuels, pour les propriétaires par étages de l'adresse de leur immeuble. Une personne ou entreprise porte le nom de son contact : ne l'indiquez que pour en créer une sans contact, et modifiez-le auprès du contact. |
| `note` | string |  | Remarque sur la partie. Elle est enregistrée sur le contact d'adresse : une communauté a la sienne, une personne ou une entreprise la partage avec son contact (note du contact). |
| `notification_channel` | Valeur : id ou code (`post`, `email`, `portal`) |  | Comment les lettres et les communications parviennent au contact. |
| `phone` | string |  | Numéro de téléphone principal du contact d'adresse, enregistré en E.164 ; les autres dans communications. |
| `po_box` | string |  | Numéro de la case postale. |
| `po_box_only` | boolean |  | True pour une case postale sans numéro : la lettre indique seulement « Case postale ». Avec un numéro dans po_box, c'est lui qui compte. |
| `street` | string |  | Nom de rue |
| `street2` | string |  | Rue 2 |
| `type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type de partie : ID ou code d'atrion.master.party.type. Il ne change que tant que la partie n'a ni membres ni mandat. |
| `website` | string |  | Site web principal du contact d'adresse ; les autres dans communications. |
| `zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
