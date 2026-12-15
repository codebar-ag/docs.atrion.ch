---
description: "Comment atrion s'appuie sur Odoo : modules propres, une société Odoo par mandat, contacts dans res.partner, rôles, opérations pour l'interface, REST et MCP."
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

| Module | Rôle | Dépend de |
|---|---|---|
| `atrion_precheck` | Vérifie si l'instance Odoo a tout ce dont atrion a besoin. | Odoo |
| `audit_trail` | Journal immuable : modifications, connexions, événements, accès en lecture. | Odoo |
| `partner_company_manual` | Chaque contact peut être une entreprise ou une personne, avec ou sans numéro de TVA. | Odoo |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Données personnelles, données d'entreprise et adresses suisses avec les codes officiels ; sans logique atrion, pour toute instance Odoo suisse. | `contacts` |
| `l10n_ch_locality` | Numéros postaux officiels (swisstopo), communes et districts (OFS), comparés chaque mois ; localité, canton et commune suivent le numéro postal. Indépendant d'atrion. | Odoo |
| `l10n_ch_bank_master` | Répertoire des banques de SIX, comparé chaque mois ; la banque d'un compte bancaire découle de l'IBAN. Indépendant d'atrion. | Odoo |
| `atrion` | Mandats, parties, contacts, données de base, opérations. | les modules ci-dessus, `contacts`, `l10n_ch` |
| `atrion_api` | REST, OAuth et MCP pour les opérations. | `atrion` |
| `atrion_permissions` | Équipes et quelles personnes travaillent pour quelle gérance. | `atrion` |
| `atrion_theme`, `atrion_feedback` | Apparence, et feedback depuis l'interface. | Odoo |

Tous les modules avec leurs dépendances sont listés sous [Apps](apps.md) ; la page de chaque app se trouve dans son domaine.

## Une société par mandat

Odoo tient les comptes par société (`res.company`). C'est pourquoi atrion crée une société propre pour chaque mandat, au nom du titulaire, avec pays Suisse et monnaie CHF ; Odoo charge pour elle le plan comptable suisse. Le mandat renvoie à sa société avec `company_id`, la société au mandat avec `atrion_mandate_id`.

La gérance elle-même est exactement une société avec `atrion_is_management_company`. Qui peut voir un mandat a sa société parmi ses sociétés autorisées : ainsi, atrion utilise les règles multi-sociétés d'Odoo au lieu de construire les siennes.

## Contacts et parties

Les personnes et les entreprises sont des contacts Odoo (`res.partner`). atrion ajoute des champs avec le préfixe `atrion_` (date de naissance, forme juridique, bloc d'adresse selon la Poste suisse et plus) et marque les siens avec `atrion_managed`. Les autres apps d'Odoo voient les mêmes contacts.

Une **partie** (`atrion.party`) est ce qui est titulaire dans un mandat : une personne, une entreprise ou une communauté. Chaque partie a un contact d'adresse (`partner_id`) auquel vont les lettres et les factures. Les membres d'une communauté sont des affiliations (`atrion.party.membership`) avec rôle, part et période.

## Rôles

atrion a deux rôles sous forme de groupes Odoo : **atrion User** (`atrion.group_user`) et **atrion Administrator** (`atrion.group_admin`). Chaque opération nomme le rôle dont elle a besoin. Les droits propres d'Odoo (listes d'accès, règles de société) s'appliquent en plus.

## Opérations

Chaque action métier, comme créer ou résilier un mandat, est une **opération** avec un nom et une version, par exemple `mandate.create` version 1. L'interface utilisateur, l'API REST et le serveur MCP appellent la même opération. Elle vérifie le rôle et les entrées, s'exécute dans un savepoint, écrit dans l'audit et traduit les erreurs de façon uniforme.

La [référence REST](../api/referenz/index.md) et les [outils MCP](../mcp/werkzeuge/index.md) en sont générés automatiquement : une nouvelle opération apparaît dans les deux sans code supplémentaire.

## Audit

`audit_trail` journalise chaque modification, chaque connexion et chaque appel via REST et MCP avec personne, canal et heure. Les entrées ne peuvent être ni modifiées ni supprimées.

## Import

Les données d'un ancien système arrivent via l'API dans une exécution d'import (`atrion.import.run`). Chaque modèle métier porte des clés d'import (`import_source`, `import_internal_key`, `import_reference`) pour qu'un enregistrement reste lié à son origine. Les détails figurent dans le [modèle de données](datenmodell.md).
