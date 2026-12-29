---
description: "atrion API property_update (PATCH /properties/{id}): Modifie des champs de l'immeuble."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_update

`PATCH /api/atrion/v1/properties/{id}`

Modifie des champs de l'immeuble. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `property.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `city` | string |  | Localité ; pour la Suisse, la localité officielle du NPA. |
| `country` | Valeur : id ou code |  | Pays : id ou code ISO ; par défaut la Suisse. |
| `date_start` | date |  | Début de la gestion ; par défaut aujourd'hui. |
| `egrid` | string |  | Identificateur fédéral de l'immeuble au registre foncier (EGRID) : CH et 12 chiffres ; unique. |
| `house_number` | string |  | Numéro de maison. |
| `house_number_suffix` | string |  | Complément du numéro, p. ex. a dans 12a. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `lease_notice_dates` | Liste de string |  | Termes de résiliation usuels du lieu au format MM-JJ, p. ex. 03-31 et 09-30 ; proposés pour les nouveaux baux à la place des termes du type de bail ; null s'il n'y en a pas. |
| `mandate` | Valeur : id ou code |  | Mandat auquel appartient l'immeuble : son id. Ne change qu'en brouillon. |
| `market_value` | number |  | Valeur vénale dans la monnaie du mandat. |
| `mortgages` | Liste de object |  | Hypothèques à ajouter ou à modifier : avec id modifiée, sans id ajoutée ; aucune n'est supprimée, une hypothèque remboursée reçoit date_end. |
| `name` | string |  | Nom de l'immeuble ; s'il est omis, « rue numéro ». |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Numéro d'immeuble, unique dans toute l'instance, p. ex. 12 ; s'il est omis, proposé à partir de la séquence. Pas de « / », qui sépare immeuble et objet (12/101). |
| `ownership_form` | Valeur : id ou code (`sole`, `co`, `joint`, `condominium`, `building_right`) |  | Forme de propriété selon le CC : id ou code de atrion.master.ownership.form (sole, co, joint, condominium, building_right). Si elle est omise, atrion la propose d'après les propriétaires actuels et le type de mandat ; null la fait proposer à nouveau. |
| `reason` | string |  | Pourquoi les données de base changent. Obligatoire dès que l'enregistrement n'est plus un brouillon et que l'un de ces champs change : city, country, date_start, egrid, house_number, house_number_suffix, mandate, name, number, street, type, vat_option_art22, vat_option_end, vat_option_full, vat_option_start, zip. Conservé uniquement si l'un d'eux change. |
| `street` | string |  | Rue. |
| `tax_value` | number |  | Valeur fiscale dans la monnaie du mandat. |
| `type` | Valeur : id ou code (`residential`, `commercial`, `mixed`, `parking`, `land`) |  | Type d'immeuble : id ou code de atrion.master.property.type. |
| `vat_option_art22` | boolean |  | Option proprement dite selon l'art. 22 LTVA (« echt optiert » dans Rimo R5) ; nécessite vat_option_start. |
| `vat_option_end` | date |  | Option pour la TVA jusqu'à ce jour ; vide tant qu'elle dure. |
| `vat_option_full` | boolean |  | L'option couvre tout l'immeuble : part de l'impôt préalable 100 % ; nécessite vat_option_start. |
| `vat_option_start` | date |  | Option pour la TVA dès ce jour (art. 22 LTVA). |
| `zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
