---
description: "atrion API mandate_create (POST /mandates): Crée un mandat."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_create

`POST /api/atrion/v1/mandates`

Crée un mandat. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `mandate.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date |  | Fin de la gestion. Indiquée à la création, le mandat commence comme résilié : il reste actif jusque-là, et une date passée le rend immédiatement archivable. Nécessite termination_reason ; uniquement atrion Administrator. Par la suite uniquement via mandate.terminate. |
| `date_start` | date |  | Début de la gestion ; par défaut aujourd'hui. Une fois le mandat actif, elle ne change qu'avec un motif. |
| `fiscal_year_end_month` | string: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` |  | Mois dont le dernier jour clôt l'exercice : 1 à 12, en texte ; par défaut 12. Une fois le mandat actif, elle ne change qu'avec un motif. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Langue de correspondance. |
| `legal_owner` | object |  | À qui appartient l'immeuble, toujours une partie : exactement l'un de party (une personne, entreprise ou communauté) et contact, qui représente sa propre partie personne ou entreprise (trouvée ou créée). Une modification ultérieure est consignée dans l'historique. |
| `legal_owner.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `legal_owner.contact.city` | string |  | Localité. |
| `legal_owner.contact.first_name` | string |  | Prénom d'une personne. |
| `legal_owner.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `legal_owner.contact.house_number` | string |  | Numéro de maison. |
| `legal_owner.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `legal_owner.contact.is_company` | boolean |  | True pour une entreprise. |
| `legal_owner.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `legal_owner.contact.last_name` | string |  | Nom de famille d'une personne. |
| `legal_owner.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `legal_owner.contact.street` | string |  | Rue. |
| `legal_owner.contact.zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
| `legal_owner.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `legal_owner.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `legal_owner.party.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `legal_owner.party.contact` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `legal_owner.party.date_start` | date ou null |  | Pour le type personne ou entreprise : le jour dès lequel elle est son propre membre ; null, aussi la valeur par défaut : personne ne le sait, cela vaut pour tous les jours. |
| `legal_owner.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `legal_owner.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `legal_owner.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `legal_owner.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `legal_owner.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `management_scope` | Valeur : id ou code (`full`, `administrative`, `technical`) |  | Type de gérance : id ou code de atrion.master.management.scope ; par défaut full. |
| `management_unit` | Valeur : id ou code |  | Gérance : id ou code de atrion.management.unit. Obligatoire si plusieurs sont actives ; par défaut : la seule active. |
| `number` | string |  | Numéro de mandat, p. ex. 1001 ; proposé à partir de la séquence s'il est omis. Ne change qu'en brouillon. |
| `retention_years` | integer |  | Nombre d'années pendant lesquelles ses documents sont conservés au moins après sa fin ; 10 ou plus, 10 par défaut. |
| `teams` | Liste de Valeur : id ou code |  | Équipes qui s'occupent du mandat, en plus de celles de sa gérance ; leurs membres le voient. La liste complète des ids ; une à la fois : team.attach et team.detach. |
| `termination_reason` | Valeur : id ou code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) |  | Pourquoi le mandat prend fin : id ou code de atrion.master.termination.reason ; à la création uniquement avec date_end. |
| `type` | Valeur : id ou code (`rental`, `condominium`, `cooperative`) | oui | Type de mandat : id ou code de atrion.master.mandate.type ; modifiable uniquement en brouillon. |
| `vat_liable` | boolean |  | La comptabilité du mandat est immatriculée à la TVA (avec vat_number). |
| `vat_liable_start` | date |  | Assujetti à la TVA à partir de ce jour ; nécessite vat_liable. |
| `vat_number` | string |  | Numéro TVA de la société du mandat. |
| `vat_option` | boolean |  | Valeur par défaut des nouveaux immeubles : option pour la TVA dès le début de leur gérance. |
| `vat_period` | string: `month`, `quarter`, `half_year`, `year` |  | À quelle fréquence le décompte TVA est dû : month, quarter (par défaut), half_year ou year. |
