---
modul: atrion
version: 20.0.2.0.3
quelle: 0eb9d9f
description: "L'app atrion : mandats, parties, contacts, gérances et données de base pour la gérance immobilière sur Odoo."
---

# atrion

Le cœur de la gérance immobilière : les mandats, les contacts et parties qui les détiennent et l'organisation de votre gérance.

## Objectif

Avec atrion, vous conduisez les mandats de votre gérance du brouillon à l'archive, avec le titulaire, la gérance et chaque changement de statut dans l'historique. Les contacts sont des personnes et des entreprises avec adresse suisse, formule d'appel, communication et comptes bancaires. Les parties réunissent des contacts, par exemple un couple marié ou une hoirie, avec le rôle et la part de chaque membre.

| App sur la page d'accueil | Ce qu'elle contient |
|---|---|
| **Gérance** | Vue d'ensemble (l'app s'ouvre dessus), mandats, parc immobilier, parties, contacts et gérances |
| **Autorisations** | Qui voit quoi, les équipes, et quelles personnes travaillent pour quelle gérance ; uniquement pour atrion Administrator |
| **Données de base** | Les listes de sélection pour les contacts, les mandats et les parties, par ordre alphabétique, et sous **Registres** les répertoires officiels de la Suisse |

## Installation

Cherchez *atrion* sous **Apps** et installez-la. Le contrôle préalable doit d'abord être entièrement vert : atrion le vérifie lui-même à l'installation et ne s'installe pas tant qu'un point est rouge. C'est l'étape 3 de l'installation ; elle a besoin entre autres de l'[audit](../administration/audit/audit_trail.md), de [Entreprise ou personne](kontakte-und-parteien/partner_company_manual.md), des apps suisses pour les [données personnelles](kontakte-und-parteien/l10n_ch_person.md), les [données d'entreprise](kontakte-und-parteien/l10n_ch_company.md), les [adresses](kontakte-und-parteien/l10n_ch_address.md), de [Localités et communes](../stammdaten/l10n_ch_locality.md) et du [répertoire des banques](../stammdaten/l10n_ch_bank_master.md).

## Fonctions

| Fonction | Où |
|---|---|
| [Vue d'ensemble](uebersicht.md) | **Gérance › Vue d'ensemble**, la page d'accueil de l'app |
| [Trouver des mandats](mandate/mandate-finden.md) | **atrion › Mandats** |
| [Créer un mandat](mandate/mandat-anlegen.md) | **atrion › Mandats › Nouveau** |
| [Activer un mandat](mandate/mandat-aktivieren.md) | Bouton **Activer** dans le mandat |
| [Résilier un mandat](mandate/mandat-kuendigen.md) | Boutons **Résilier** et **Révoquer la résiliation** dans le mandat |
| [Archiver un mandat](mandate/mandat-archivieren.md) | Boutons **Archiver** et **Réactiver** dans le mandat |
| [Créer un contact](kontakte-und-parteien/kontakt-anlegen.md) | **atrion › Contacts › Nouveau** |
| [Consulter un contact](kontakte-und-parteien/kontakt-ansehen.md) | **atrion › Contacts** |
| [Tenir un contact à jour](kontakte-und-parteien/kontakt-pflegen.md) | **atrion › Contacts**, onglets **Communication** et **Adresses** |
| [Saisir une partie](kontakte-und-parteien/partei-anlegen.md) | **atrion › Parties › Nouveau** |
| [Consulter les parties](kontakte-und-parteien/parteien.md) | **atrion › Parties** |
| [Gérances](organisation/verwaltungen.md) | **atrion › Gérance** |
| [Créer une gérance](organisation/verwaltung-anlegen.md) | **atrion › Gérance › Nouveau** |
| [Parc immobilier : immeubles, bâtiments, objets, propriété, vacance](bestand/index.md) | **Parc immobilier** |
| [EGID et EWID du RegBL](bestand/index.md#regbl) | Boutons **Rechercher dans le RegBL** et **Proposer les EWID** dans le bâtiment, **Parc immobilier › Identifiants RegBL manquants** |
| [Comment tout s'organise](organisation/index.md) | Société de gérance, gérance, mandat, immeuble, bâtiment, objet |
| [Qui voit quoi](../administration/berechtigungen/wer-sieht-was.md) | **Autorisations › Qui voit quoi**, la page d'accueil de l'app |
| [Créer une équipe](../administration/berechtigungen/team-anlegen.md) | **Autorisations › Équipes › Nouveau** |
| [Personnes d'une gérance](../administration/berechtigungen/personen-einer-verwaltung.md) | **atrion › Gérance**, onglet **Utilisateurs** |
| [Gérances et équipes d'une personne](../administration/berechtigungen/verwaltungen-einer-person.md) | **Autorisations › Utilisateurs** |
| [Données de base en un coup d'œil](../stammdaten/stammdaten-uebersicht.md) | **Données de base**, toutes les listes |
| [Consulter les données de base](../stammdaten/stammdaten-ansehen.md) | **Données de base › Contacts, Mandats, Parties** |
| [Tenir les données de base à jour](../stammdaten/stammdaten-pflegen.md) | **Données de base ›** liste **› Nouveau** |
| [Numéros postaux, communes et districts](../stammdaten/l10n_ch_locality.md) | **Données de base › Registres**, en lecture seule |
| [Répertoire des banques](../stammdaten/l10n_ch_bank_master.md) | **Données de base › Registres › Répertoire des banques**, en lecture seule |

Tout ce que vous faites dans l'interface, les programmes connectés et les assistants d'IA peuvent le faire de la même façon via l'[API atrion](../../api/atrion_api.md), avec les mêmes règles et les mêmes droits.

## Paramètres

Aucun paramètre propre. L'entreprise qui gère est l'entreprise principale de la base de données. La durée de conservation d'un mandat figure dans le mandat (10 ans par défaut).

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | Consulter, créer et modifier des mandats, des parties et des contacts, consulter les données de base ; voit les mandats de ses propres gérances (voir [Autorisations](../administration/berechtigungen/index.md)) et ceux qu'elle a ouverts |
| **atrion Administrator** | En plus activer, résilier, archiver et réactiver des mandats, corriger des affiliations, tenir à jour les gérances et les données de base et utiliser les apps **Autorisations**, **API** et **MCP** ; voit tous les mandats |

Vous définissez le rôle sous [Définir les droits d'accès](../administration/zugriffsrechte-setzen.md), dans la section **atrion**. Les données personnelles comme la date de naissance ou la nationalité ne sont visibles que pour les personnes disposant du droit correspondant.
