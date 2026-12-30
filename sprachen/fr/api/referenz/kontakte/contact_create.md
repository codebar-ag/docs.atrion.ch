---
description: "atrion API contact_create (POST /contacts): Crée un contact."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_create

`POST /api/atrion/v1/contacts`

Crée un contact. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `contact.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `academic_title` | string |  | Par exemple Dr ou Prof. |
| `address_block_manual` | boolean |  | Conserver le bloc d'adresse tel que saisi; il n'est plus généré. |
| `allow_duplicate` | boolean |  | Créer même si un doublon possible existe (sinon 409 possible-duplicate avec les candidats). |
| `bank_accounts` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `business_uid` | string |  | Numéro d'identification des entreprises (IDE), CHE-123.456.789. Conservé dans l'identifiant CH_EN. |
| `canton` | Valeur : id ou code |  | Statut |
| `canton_of_origin` | Valeur : id ou code |  | Canton d'origine |
| `care_of` | string |  | c/o |
| `city` | string |  | Localité |
| `commercial_register` | string |  | Par exemple CH-020.3.012.345-6. |
| `communications` | Liste de object |  | La liste complète : les entrées avec id sont modifiées, celles sans id ajoutées, celles manquantes archivées. |
| `company` | Valeur : id ou code |  | Entreprise dont cette personne est l'interlocuteur. |
| `country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `date_of_birth` | date |  | Date de naissance |
| `date_of_death` | date |  | Date de décès |
| `email` | string |  | Adresse e-mail principale, enregistrée en minuscules ; les autres dans communications. |
| `employer` | string |  | Employeur |
| `first_name` | string |  | Prénom |
| `gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe |
| `house_number` | string |  | Maison |
| `house_number_suffix` | string |  | Par exemple a dans 12a. |
| `import_internal_key` | string |  | Clé d'import interne |
| `import_reference` | string |  | Ancien numéro |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Source d'import |
| `industry` | Valeur : id ou code |  | Branche ou profession : id ou code de res.partner.industry (données de base). |
| `is_company` | boolean |  | True pour une entreprise, false pour une personne. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Langue de correspondance. |
| `last_name` | string |  | Nom |
| `legal_form` | Valeur : id ou code (`sole_proprietorship`, `partnership`, `limited_partnership`, `partnership_limited_by_shares`, `ag`, `gmbh`, `cooperative`, `association`, `foundation`, `foreign_branch`, `special_form`, `collective_investment_partnership`, `sicav`, `sicaf`, `public_institution`, `non_commercial_procuration`, `family_community_head`, `swiss_branch`, `federal_administration`, `cantonal_administration`, `district_administration`, `municipal_administration`, `public_body`, `federal_enterprise`, `cantonal_enterprise`, `district_enterprise`, `municipal_enterprise`, `public_corporation_enterprise`, `simple_partnership`, `foreign_branch_unregistered`, `foreign_public_enterprise`, `foreign_public_administration`, `international_organisation`, `other_cooperative`, `trust`, `fund`, `foreign_enterprise`, `other`) |  | Forme juridique |
| `marital_status` | Valeur : id ou code (`single`, `married`, `widowed`, `divorced`, `unmarried`, `registered_partnership`, `dissolved_partnership`, `unknown`) |  | État civil |
| `name` | string |  | Nom complet ; pour les personnes, composé du prénom et du nom s'il est omis. |
| `name_addition` | string |  | Ligne supplémentaire dans le bloc d'adresse. |
| `nationality` | Valeur : id ou code |  | Nationalité : id ou code ISO 3166 du pays, p. ex. CH. |
| `nickname` | string |  | Nom sous lequel la personne est connue (eCH-0011 callName). |
| `note` | string |  | Notes |
| `notification_channel` | Valeur : id ou code (`post`, `email`, `portal`) |  | Comment les lettres et les communications parviennent au contact. |
| `occupation` | string |  | Poste |
| `phone` | string |  | Numéro de téléphone principal, enregistré en E.164 (selon le pays du contact) ; les autres dans communications. |
| `place_of_origin` | string |  | Pour les citoyens suisses ; plusieurs séparés par des virgules, le canton d'origine se rapporte au premier. |
| `po_box` | string |  | Numéro de la case postale. |
| `po_box_only` | boolean |  | True pour une case postale sans numéro : la lettre indique seulement « Case postale ». Avec un numéro dans po_box, c'est lui qui compte. |
| `residence_permit` | Valeur : id ou code (`b`, `c`, `ci`, `f`, `g`, `l`, `n`, `s`, `notifiable`, `diplomat`, `international_official`, `unassigned`) |  | Autorisation de séjour |
| `residence_permit_agreement` | string: `eu_efta`, `other` |  | Sous-catégorie selon eCH-0006 ; vide si elle n'est pas connue. |
| `residence_permit_until` | date |  | Autorisation de séjour valable jusqu'au |
| `search_key` | string |  | Nom court pour trouver rapidement le contact. |
| `street` | string |  | Nom de rue |
| `street2` | string |  | Rue 2 |
| `tags` | Liste de Valeur : id ou code |  | Étiquettes |
| `vat_number` | string |  | Vous pouvez utiliser '/' pour indiquer que le client ne possède pas de numéro d'identification fiscale. |
| `website` | string |  | Site web principal ; les autres dans communications. |
| `zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
