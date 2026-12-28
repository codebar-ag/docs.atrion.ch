---
description: "Comment atrion s'appuie sur Odoo : un module par domaine, une société Odoo par mandat, contacts dans res.partner, rôles, opérations pour UI, REST et MCP."
---

# atrion et Odoo

atrion n'est pas une plateforme à part, mais un ensemble de modules pour Odoo 20. Tout ce qu'Odoo fait déjà bien, atrion l'utilise directement : contacts, comptabilité, messages, droits. atrion ajoute seulement ce dont une gérance immobilière a besoin.

```mermaid
flowchart TB
    subgraph Canaux
        UI[Interface utilisateur]
        REST[API REST<br>/api/atrion/v1]
        MCP[Serveur MCP<br>/atrion/mcp]
    end
    UI --> OP
    REST --> OP
    MCP --> OP
    OP[Opérations<br>Droits · Contrôles · Audit] --> M
    subgraph Modules atrion
        M[atrion.mandate · atrion.party<br>atrion.party.membership · Données de base]
    end
    M --> O
    subgraph Odoo
        O[res.company · res.partner<br>res.partner.bank · Comptabilité · mail]
    end
```

## Modules

| Module | Tâche |
|---|---|
| `atrion_precheck` | Vérifie si l'instance Odoo a tout ce dont atrion a besoin. |
| `audit_trail` | Journal immuable : modifications, connexions, événements, accès en lecture. |
| `partner_company_manual` | Chaque contact peut être une entreprise ou une personne, avec ou sans numéro de TVA. |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Données personnelles, données d'entreprise et adresses suisses avec les codes officiels ; sans logique atrion, pour toute instance Odoo suisse. |
| `l10n_ch_locality` | Numéros postaux officiels (swisstopo), communes et districts (OFS), comparés chaque mois ; localité, canton et commune suivent le numéro postal. Indépendant d'atrion. |
| `l10n_ch_bank_master` | Répertoire des banques de SIX, comparé chaque mois ; la banque d'un compte bancaire découle de l'IBAN. Indépendant d'atrion. |
| `atrion_base` | Rôles, gérances, équipes, le mandat avec sa société et qui le voit, les opérations et les sessions d'essai. |
| `atrion_settings` | Paramètres métier en un seul endroit : valeur par défaut, valeur de l'instance et, là où c'est utile, une valeur propre à chaque mandat. |
| `atrion_master_data` | Les listes de sélection (données de base) et les registres suisses. |
| `atrion_parties` | Contacts, parties, affiliations et relations. |
| `atrion_mandates` | Titulaire, données de base, résiliation, formulaire, dialogues et opérations des mandats. |
| `atrion_properties` | Immeubles, bâtiments, objets, propriété, occupation, RegBL et la vue d'ensemble. |
| `atrion_contracts` | Baux avec locataire, loyer, garantie de loyer, cautionnement, résiliation et état locatif. |
| `atrion_quality` | Les contrôles de données en arrière-plan et leurs constats. |
| `atrion` | Méta-module : installe les modules de domaine ci-dessus. Une instance installe `atrion`, puis les autres apps. |
| `atrion_api` | REST, OAuth et MCP pour les opérations. |
| `atrion_accounting` | Reprend l'assujettissement à la TVA et la période de décompte du mandat dans la comptabilité d'Odoo Enterprise. |
| `atrion_ai`, `atrion_kai` | Fournisseurs d'IA, leurs clés, utilisations et coûts ; Kai répond aux questions spécialisées avec ses sources. |
| `atrion_documents`, `atrion_lease_forms` | Documents des mandats avec modèles et en-tête ; formules officielles pour le loyer initial. |
| `atrion_inbox` | Entrée : lire, attribuer et classer les documents. |
| `atrion_privacy` | Renseignement, rectification et effacement selon la loi sur la protection des données, listes d'adresses et d'anniversaires. |
| `atrion_setup` | La commande `odoo atrion_setup` : configure une instance à partir de variables d'environnement. |
| `atrion_theme`, `feedback_widget` | Apparence, et feedback depuis l'interface. |

Chaque module de domaine ne dépend que du précédent et ne connaît aucun modèle d'un domaine ultérieur. Les noms techniques portent donc leur domaine : identifiants XML comme `atrion_base.group_user`, `atrion_master_data.master_communication_type_mobile` ou `atrion_mandates.view_mandate_form`, imports Python comme `odoo.addons.atrion_base.operations`. Les modèles gardent leurs noms (`atrion.mandate`, `atrion.party` …).

Tous les modules avec leurs dépendances sont listés sous [Apps](apps.md) ; la page de chaque app se trouve dans son domaine.

## Une société par mandat

Odoo tient les comptes par société (`res.company`). C'est pourquoi atrion crée une société propre pour chaque mandat, au nom du titulaire, avec pays Suisse et monnaie CHF ; Odoo charge pour elle le plan comptable suisse. Le mandat renvoie à sa société avec `company_id`, la société au mandat avec `atrion_mandate_id`.

La gérance elle-même est exactement une société avec `atrion_is_management_company`. Qui peut voir un mandat a sa société parmi ses sociétés autorisées : ainsi, atrion utilise les règles multi-sociétés d'Odoo au lieu de construire les siennes.

## Contacts et parties

Les personnes et les entreprises sont des contacts Odoo (`res.partner`). atrion ajoute des champs avec le préfixe `atrion_` (date de naissance, forme juridique, bloc d'adresse selon la Poste suisse et plus) et marque les siens avec `atrion_managed`. Les autres apps d'Odoo voient les mêmes contacts.

Une **partie** (`atrion.party`) est ce qui est titulaire dans un mandat : une personne, une entreprise ou une communauté. Chaque partie a un contact d'adresse (`partner_id`) auquel vont les lettres et les factures. Les membres d'une communauté sont des affiliations (`atrion.party.membership`) avec rôle, part et période.

## Rôles

atrion a deux rôles sous forme de groupes Odoo : **atrion User** (`atrion_base.group_user`) et **atrion Administrator** (`atrion_base.group_admin`). Chaque opération nomme le rôle dont elle a besoin. Les droits propres d'Odoo (listes d'accès, règles de société) s'appliquent en plus.

## Opérations

Chaque action métier, comme créer ou résilier un mandat, est une **opération** avec un nom et une version, par exemple `mandate.create` version 1. L'interface utilisateur, l'API REST et le serveur MCP appellent la même opération. Elle vérifie le rôle et les entrées, s'exécute dans un savepoint, écrit dans l'audit et traduit les erreurs de façon uniforme.

La [référence REST](../api/referenz/index.md) et les [outils MCP](../mcp/werkzeuge/index.md) en sont générés automatiquement : une nouvelle opération apparaît dans les deux sans code supplémentaire.

## Audit

`audit_trail` journalise chaque modification, chaque connexion et chaque appel via REST et MCP avec personne, canal et heure. Les entrées ne peuvent être ni modifiées ni supprimées.

## Import

Les données d'un ancien système arrivent via l'API par l'importateur atrion, un client API ordinaire. Chaque modèle métier porte des clés d'import (`import_source`, `import_internal_key`, `import_reference`) pour qu'un enregistrement reste lié à son origine ; atrion lui-même ne recherche jamais par elles. Une session d'essai (`dry_run_session`) relie un essai en plusieurs lots. Il y a un seul import par instance ; atrion en refuse un deuxième. atrion n'a pas d'exécutions d'import annulables ni de remise à zéro de toutes les données métier. Les détails figurent dans les [bases de l'API](../api/grundlagen.md) et le [modèle de données](datenmodell.md).
