---
description: "atrion API lease_update (PATCH /leases/{id}): Modifie des champs du bail."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_update

`PATCH /api/atrion/v1/leases/{id}`

Modifie des champs du bail. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `agreements` | string |  | Conventions particulières (HTML). |
| `correspondence_contact` | Valeur : id ou code |  | Avec correspondence_to contact : id du contact. Il vaut pour le locataire pour lequel il a été indiqué. |
| `correspondence_to` | string: `party`, `unit`, `contact` |  | Où vont les lettres : party (adresse du locataire, par défaut), unit (adresse de l'immeuble, du début à la fin du bail ; avant et après, l'adresse du locataire) ou contact. |
| `date_fixed_end` | date |  | Durée déterminée jusqu'au ; null : durée indéterminée. |
| `date_signed` | date |  | Quand le bail a été signé. |
| `date_start` | date |  | Premier jour du bail. |
| `family_home` | boolean |  | Logement d'une famille : une résiliation exige le consentement des deux conjoints ou partenaires. |
| `furnished_room` | boolean |  | Une chambre meublée louée séparément : un délai de congé de deux semaines suffit (art. 266e CO). |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `index_clause` | boolean |  | Bail indexé : le loyer suit l'indice des prix à la consommation (art. 269b CO). L'indice sur lequel il repose figure dans le loyer (index_month, index_base_month, index_value). False retire la clause avec ses conditions. |
| `index_clause_below` | boolean |  | Si le loyer peut descendre au-dessous du premier. |
| `index_clause_flat_rates` | boolean |  | Si les forfaits des frais accessoires suivent aussi l'indice. |
| `index_clause_interval` | integer |  | Nombre minimal de mois entre deux adaptations ; 0 : rien de convenu. |
| `index_clause_max_rent` | number |  | Loyer net maximal par mois en CHF ; 0 : rien de convenu. |
| `index_clause_month` | integer |  | Mois de l'année où le loyer est adapté, 1 à 12 ; 0 : n'importe quel mois. |
| `index_clause_notice` | integer |  | Combien de temps à l'avance une adaptation est annoncée, en index_clause_notice_unit ; 0 : rien de convenu. |
| `index_clause_notice_unit` | string: `days`, `months` |  | Unité de index_clause_notice : jours ou mois ; mois si elle est omise. |
| `index_clause_share` | number |  | Part du renchérissement répercutée en pour cent, au plus 100 ; 100 pour une nouvelle clause sans indication. |
| `index_clause_threshold` | number |  | Points dont l'indice doit changer avant que le loyer soit adapté ; 0 : rien de convenu. |
| `initial_form_first_letting` | boolean |  | L'objet n'a jamais été loué : il n'y a pas de loyer précédent. |
| `initial_form_improvements` | boolean |  | Le loyer augmente en raison d'améliorations créant des plus-values. |
| `initial_form_increase_reason` | string |  | Obligatoire si le loyer initial est supérieur au précédent, et pour une première location. Dans la langue de la formule. |
| `initial_form_previous_advance` | number |  | Acompte précédent de frais accessoires en CHF par mois. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_cost_level` | date |  | Jour jusqu'auquel les hausses de coûts sont réglées dans le loyer précédent. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_flat` | number |  | Frais accessoires forfaitaires précédents en CHF par mois. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_index` | Valeur : id ou code |  | Indice des prix à la consommation du loyer précédent : id de price_index. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_net` | number |  | Loyer net précédent en CHF par mois ; 0 : inconnu. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_rate` | number |  | Taux de référence du loyer précédent en pour cent ; 0 : inconnu. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_since` | date |  | Premier jour du loyer précédent. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_previous_until` | date |  | Dernier jour du loyer précédent ; par défaut la veille du bail. Utilisé uniquement tant qu'atrion n'a pas de loyer d'un bail précédent. |
| `initial_form_reservations` | string |  | Pour des hausses ultérieures, du bail précédent ou de la dernière adaptation. |
| `initial_form_subsidies` | string: `no`, `yes` |  | Seulement si le loyer augmente en raison d'améliorations créant des plus-values : si des subventions publiques ont été reçues. |
| `invoice_contact` | Valeur : id ou code |  | Avec invoice_to contact : id du contact. |
| `invoice_to` | string: `party`, `unit`, `contact` |  | Où vont les factures : party (adresse de facturation du locataire, sinon là où vont les lettres, par défaut), unit ou contact. |
| `joint_liability` | boolean |  | Si les membres d'une communauté (couple, colocation) répondent chacun de la totalité du loyer ; par défaut true. |
| `main_lease` | Valeur : id ou code |  | Le bail dont celui-ci fait partie, p. ex. celui de l'appartement pour une place de parc : son id. Même mandat et même locataire ; sans indication, le locataire en est repris. |
| `min_end_landlord` | date |  | Durée minimale : le premier jour pour lequel le bailleur peut mettre fin au bail. |
| `min_end_tenant` | date |  | Durée minimale : le premier jour pour lequel le locataire peut mettre fin au bail. |
| `note` | string |  | Note interne. |
| `notice_dates` | Liste de string |  | Jours de l'année pour lesquels le bail peut être résilié, MM-JJ, p. ex. 03-31 ; null : chaque fin de mois. |
| `notice_months` | integer |  | Délai de congé en mois ; proposé par le type de bail. |
| `notice_weeks` | integer |  | Délai de congé en semaines au lieu de mois. |
| `option_count` | integer |  | Combien de fois elle peut être exercée ; 0 : non indiqué. |
| `option_date` | date |  | Le jour à partir duquel l'option prolonge le bail. |
| `option_kind` | string: `real`, `not_real` |  | Option du locataire de prolonger le bail : real (aux conditions connues) ou not_real (les conditions sont convenues le moment venu) ; null : aucune, ce qui retire ses conditions. |
| `option_months` | integer |  | Nombre de mois dont l'option prolonge le bail, chaque fois ; 0 : non indiqué. |
| `option_until` | date |  | Dernier jour où le locataire peut exercer l'option. |
| `persons` | integer |  | Nombre de personnes. |
| `previous_tenant_number` | string |  | Numéro du locataire dans l'ancien système, seulement pour la recherche. |
| `purpose` | string |  | Usage prévu. |
| `reason` | string |  | Pourquoi les données de base changent. Obligatoire dès que l'enregistrement n'est plus un brouillon et que l'un de ces champs change : date_start, joint_liability, type, unit, vat_option_end, vat_option_start. Conservé uniquement si l'un d'eux change. |
| `separately_terminable` | boolean |  | Si un bail lié peut prendre fin sans son bail principal. |
| `tenant` | object |  | Le locataire : exactement l'un de party (une partie existante par id ou les données d'une nouvelle personne, entreprise ou communauté) et contact, qui représente sa propre partie de personne ou d'entreprise (trouvée ou créée). Peut être omis en brouillon ; après l'activation, le locataire change avec lease.change_tenant. |
| `tenant.contact` | object |  | Un contact existant (id) ou les données d'un nouveau. |
| `tenant.contact.allow_duplicate` | boolean |  | Créer même si un contact portant le même nom existe. |
| `tenant.contact.city` | string |  | Localité. |
| `tenant.contact.first_name` | string |  | Prénom d'une personne. |
| `tenant.contact.gender` | Valeur : id ou code (`male`, `female`, `other`) |  | Sexe d'une personne : id ou code. |
| `tenant.contact.house_number` | string |  | Numéro de maison. |
| `tenant.contact.id` | uuid |  | Id d'un contact existant ; à omettre pour en créer un. |
| `tenant.contact.is_company` | boolean |  | True pour une entreprise. |
| `tenant.contact.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `tenant.contact.last_name` | string |  | Nom de famille d'une personne. |
| `tenant.contact.name` | string |  | Nom d'une entreprise, ou nom complet d'une personne. |
| `tenant.contact.street` | string |  | Rue. |
| `tenant.contact.zip` | string |  | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
| `tenant.party` | object |  | Une partie existante (id) ou les données d'une nouvelle. |
| `tenant.party.allow_duplicate` | boolean |  | Créer même si une communauté ayant les mêmes membres existe. |
| `tenant.party.community_type` | Valeur : id ou code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Type d'une nouvelle communauté : id ou code. |
| `tenant.party.contact` | Valeur : id ou code |  | Pour le type personne ou entreprise : le contact existant. |
| `tenant.party.date_start` | date ou null |  | Pour le type personne ou entreprise : le jour dès lequel elle est son propre membre ; null, aussi la valeur par défaut : personne ne le sait, cela vaut pour tous les jours. |
| `tenant.party.id` | uuid |  | Id d'une partie existante ; à omettre pour en créer une. |
| `tenant.party.lang` | string |  | Langue de correspondance, p. ex. de_CH. |
| `tenant.party.members` | Liste de object |  | Membres d'une nouvelle communauté. |
| `tenant.party.name` | string |  | Nom ; pour une communauté, composé à partir des membres s'il est omis. |
| `tenant.party.type` | Valeur : id ou code (`individual`, `company`, `community`) |  | Type d'une nouvelle partie : id ou code. |
| `type` | Valeur : id ou code (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Type de bail : id ou code de atrion.master.lease.type ; sans indication, proposé d'après le type et l'utilisation de l'objet. |
| `unit` | Valeur : id ou code |  | L'unique objet loué : son id. Un appartement et sa place de parc sont deux baux. |
| `vat_option_end` | date |  | Option pour la TVA jusqu'à ce jour ; vide tant qu'elle dure. Elle prend fin dans tous les cas avec le bail et avec l'option de l'immeuble. |
| `vat_option_start` | date |  | Option pour la TVA dès ce jour (art. 22 LTVA) ; null : pas d'option. Sans indication pour un nouveau bail : son début, si l'immeuble est soumis à l'option ce jour-là. Seulement tant que l'immeuble est soumis à l'option ; jamais pour un bail d'habitation ou ce qui l'accompagne. |
