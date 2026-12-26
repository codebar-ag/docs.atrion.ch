---
description: "atrion API party_create (POST /parties): Crée une partie."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_create

`POST /api/atrion/v1/parties`

Crée une partie. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `party.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `communications` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `bank_accounts` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `allow_duplicate` | boolean |  | Créer même si un doublon possible existe (sinon 409 possible-duplicate avec les candidats). |
| `members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `contact_id` | uuid |  | Pour le type personne ou entreprise : le contact existant. Sans lui, un nouveau contact est créé à partir de name. |
| `date_start` | date |  | Pour une personne ou une entreprise : membre depuis ; par défaut aujourd'hui. |
| `name` | string |  | Nom. Uniquement pour une nouvelle personne ou entreprise sans contact_id (le nom du nouveau contact). Une personne ou entreprise porte le nom de son contact ; le nom d'une communauté est formé de ses membres actuels et de son type et ne peut pas être indiqué. |
| `type` | Valeur : id ou code (`individual`, `company`, `community`) | oui | Type de partie : id ou code de atrion.master.party.type. |
| `subtype` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type de communauté : id ou code de atrion.master.community.type ; uniquement pour le type communauté. |
| `decedent` | Valeur : id ou code |  | Pour une communauté héréditaire : la personne décédée (contact) ; la communauté porte son nom. |
| `notification_channel` | Valeur : id ou code (`post`, `email`, `portal`) |  | Comment les lettres et les communications parviennent au contact. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Langue de correspondance. |
| `email` | string |  | Adresse e-mail principale du contact d'adresse, enregistrée en minuscules ; les autres dans communications. |
| `phone` | string |  | Numéro de téléphone principal du contact d'adresse, enregistré en E.164 ; les autres dans communications. |
| `website` | string |  | Site web principal du contact d'adresse ; les autres dans communications. |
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
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
