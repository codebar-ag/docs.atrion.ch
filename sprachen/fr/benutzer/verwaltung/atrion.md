---
modul: atrion
version: 20.0.3.0.0
quelle: f191fce9
description: "L'app atrion : mandats, parties, contacts, gérances et données de base pour la gérance immobilière sur Odoo."
---

# atrion

Le cœur de la gérance immobilière : les mandats, les contacts et parties qui les détiennent et l'organisation de votre gérance.

## Objectif

Avec atrion, vous conduisez les mandats de votre gérance du brouillon à l'archive, avec le titulaire, la gérance et chaque changement de statut dans l'historique. Les contacts sont des personnes et des entreprises avec adresse suisse, formule d'appel, communication et comptes bancaires. Les parties réunissent des contacts, par exemple un couple marié ou une hoirie, avec le rôle et la part de chaque membre.

| App sur la page d'accueil | Ce qu'elle contient |
|---|---|
| **Gérance** | **Vue d'ensemble** (l'app s'ouvre dessus), **Mandats** (gérances et mandats), **Parc immobilier** (immeubles, bâtiments, objets), **Baux**, **PPE** (immeubles en PPE et propriétaires des objets), **Contacts** (contacts et parties) et **Paramètres** |
| **Autorisations** | Qui voit quoi, les équipes, leurs membres et les mandats dont elles s'occupent ; uniquement pour atrion Administrator |
| **Données de base** | Les listes de sélection pour les contacts, les mandats, les parties et le parc immobilier, par ordre alphabétique, et sous **Registres** les répertoires officiels de la Suisse |

## Installation

Cherchez *atrion* sous **Apps** et installez-la. atrion apporte ses domaines comme modules à part et les installe tous : base (gérances, équipes, droits), paramètres, données de base, contacts et parties, mandats, parc immobilier, baux, qualité des données et le lien avec la comptabilité. Suivent les autres apps de la suite : API et MCP, IA, Kai, documents, formules de bail, entrée et protection des données ; en général, votre partenaire d'hébergement installe tout d'un coup. Le contrôle préalable doit d'abord être entièrement vert : atrion le vérifie lui-même à l'installation et ne s'installe pas tant qu'un point est rouge. C'est l'étape 3 de l'installation ; elle a besoin entre autres de l'[audit](../administration/audit/audit_trail.md), de [Entreprise ou personne](kontakte-und-parteien/partner_company_manual.md), des apps suisses pour les [données personnelles](kontakte-und-parteien/l10n_ch_person.md), les [données d'entreprise](kontakte-und-parteien/l10n_ch_company.md), les [adresses](kontakte-und-parteien/l10n_ch_address.md), de [Localités et communes](../stammdaten/l10n_ch_locality.md) et du [répertoire des banques](../stammdaten/l10n_ch_bank_master.md), ainsi que des registres suisses pour les entreprises de ZEFIX et les bâtiments du RegBL.

## Fonctions

| Fonction | Où |
|---|---|
| [Vue d'ensemble](uebersicht.md) | **Gérance › Vue d'ensemble**, la page d'accueil de l'app |
| [Trouver des mandats](mandate/mandate-finden.md) | **Gérance › Mandats › Mandats** |
| [Créer un mandat](mandate/mandat-anlegen.md) | **Gérance › Mandats › Mandats › Nouveau** |
| [Activer un mandat](mandate/mandat-aktivieren.md) | Bouton **Activer** dans le mandat ; pour atrion User **Demander l'activation** |
| [Résilier un mandat](mandate/mandat-kuendigen.md) | Boutons **Résilier** et **Révoquer la résiliation** dans le mandat |
| [Archiver un mandat](mandate/mandat-archivieren.md) | Boutons **Archiver** et **Réactiver** dans le mandat |
| [Traiter les constats des contrôles](../datenqualitaet/befunde-bearbeiten.md) | App **Qualité des données › Constats**, **Reprendre** et **Écarter** aussi pour plusieurs constats sélectionnés |
| [Régler les contrôles](../datenqualitaet/pruefungen-einstellen.md) | **Qualité des données › Configuration** (atrion Administrator), bouton **Contrôler maintenant** pour les contrôles sélectionnés |
| [Confirmer les comptes bancaires des mandats](../datenqualitaet/index.md#confirmer-les-comptes-bancaires-des-mandats) | Mandat ou contact, onglet **Banque**, bouton **Confirmer**, ou **Qualité des données › Constats**, bouton **Confirmer les comptes** |
| [Modifier les données de base d'un mandat actif](mandate/mandat-anlegen.md#remarques) | Bouton **Modifier les données de base** dans le mandat |
| [Créer un contact](kontakte-und-parteien/kontakt-anlegen.md) | **Gérance › Contacts › Contacts › Nouveau** |
| [Consulter un contact](kontakte-und-parteien/kontakt-ansehen.md) | **Gérance › Contacts › Contacts** ; depuis l'app **Contacts** avec **Ouvrir dans atrion** |
| [Tenir un contact à jour](kontakte-und-parteien/kontakt-pflegen.md) | **Gérance › Contacts › Contacts**, champs **E-mail**, **Téléphone** et **Site web**, onglet **Adresses et communication** |
| [Personnes de contact d'une entreprise](kontakte-und-parteien/ansprechpersonen.md) | Onglet **Personnes de contact** d'une entreprise, bouton **Ajouter une personne de contact** |
| [Relations entre contacts](kontakte-und-parteien/beziehungen.md) | Onglet **Relations** d'un contact, boutons **Ajouter une relation**, **Terminer** et **Corriger** |
| [Saisir une partie](kontakte-und-parteien/partei-anlegen.md) | **Gérance › Contacts › Parties › Nouveau** |
| [Consulter les parties](kontakte-und-parteien/parteien.md) | **Gérance › Contacts › Parties** |
| [Gérances](organisation/verwaltungen.md) | **Gérance › Mandats › Gérances** |
| [Créer une gérance](organisation/verwaltung-anlegen.md) | **Gérance › Mandats › Gérances › Nouveau** |
| [Parc immobilier : immeubles, bâtiments, objets, propriété, vacance](bestand/index.md) | **Gérance › Parc immobilier** |
| [Terminer un immeuble, remettre ses baux](bestand/index.md#terminer-un-immeuble) | Boutons **Terminer** et **Annuler la fin** dans l'immeuble (atrion Administrator) |
| [Baux : locataire, loyer, garantie de loyer, résiliation, état locatif](mietvertraege/index.md) | **Gérance › Baux** |
| [Loyer théorique](bestand/soll-mietzins.md) | Onglet **Loyer** de l'objet, **Gérance › Parc immobilier › Loyers théoriques** |
| [Objet pour le bail](bestand/objekt-mietvertrag.md) | Onglet **Bail** de l'objet : désignation, annexes, usage commun, note |
| [Numéros externes d'un objet](bestand/externe-nummern.md) | Onglet **Clés et numéros** de l'objet |
| [Aménagement et équipement d'un objet](bestand/ausstattung.md) | Section **Aménagement** de l'objet, filtres dans **Gérance › Parc immobilier › Objets** |
| [Clés de répartition d'un objet : surface, quote-part, dérogations](bestand/index.md#cles) | Onglet **Clés et numéros** de l'objet, onglet **Clés** de l'immeuble |
| [Hypothèques d'un immeuble](bestand/index.md#financement) | Onglet **Finances** de l'immeuble, à titre d'information |
| [Propriété par étages : propriétaires des objets, vue de l'immeuble, quotes-parts](bestand/index.md#propriete-par-etages) | Onglet **Propriété** de l'objet et de l'immeuble, bouton **Quotes-parts** de l'immeuble, **Gérance › PPE** |
| [EGID et EWID du RegBL](bestand/index.md#regbl) | Boutons **Rechercher dans le RegBL** et **Proposer les EWID** dans le bâtiment, filtres **Sans EGID** et **Sans EWID** dans le **Parc immobilier** |
| [Comment tout s'organise](organisation/index.md) | Société de gérance, gérance, mandat, immeuble, bâtiment, objet |
| [Paramètres](atrion_settings.md) | **Gérance › Paramètres** (atrion Administrator) |
| [Qui voit quoi](../administration/berechtigungen/wer-sieht-was.md) | **Autorisations › Qui voit quoi**, la page d'accueil de l'app |
| [Créer une équipe](../administration/berechtigungen/team-anlegen.md) | **Autorisations › Équipes › Nouveau** |
| [Qui travaille pour une gérance](../administration/berechtigungen/personen-einer-verwaltung.md) | **Gérance › Mandats › Gérances**, onglet **Équipes** |
| [Équipes d'une personne](../administration/berechtigungen/verwaltungen-einer-person.md) | **Autorisations › Utilisateurs** |
| [Données de base en un coup d'œil](../stammdaten/stammdaten-uebersicht.md) | **Données de base**, toutes les listes (atrion Administrator) |
| [Consulter les données de base](../stammdaten/stammdaten-ansehen.md) | **Données de base › Contacts, Mandats, Parties, Parc immobilier** (atrion Administrator) |
| [Tenir les données de base à jour](../stammdaten/stammdaten-pflegen.md) | **Données de base ›** liste **› Nouveau** |
| [Numéros postaux, communes, districts et rues](../stammdaten/l10n_ch_locality.md) | **Données de base › Registres**, en lecture seule |
| [Répertoire des banques](../stammdaten/l10n_ch_bank_master.md) | **Données de base › Registres › Répertoire des banques**, en lecture seule |
| [Consulter l'historique](../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) | Onglet **Historique** dans chaque enregistrement d'atrion |

En haut de chaque formulaire, des boutons mènent à ce qui en fait partie, par exemple dans un mandat à la gérance, aux propriétaires, aux immeubles, bâtiments, objets et objets vacants, dans une partie à ses contacts, immeubles et mandats, et dans un contact à ses parties et immeubles. Chaque bouton indique le nombre ; s'il n'y a qu'un seul enregistrement, il l'ouvre directement. S'il n'y a pas assez de place, les autres se trouvent sous **Plus**.

Chaque enregistrement d'atrion a l'onglet **Historique** avec ses modifications et événements issus de l'[audit](../administration/audit/audit_trail.md) : quand, qui, par quel canal, avant et après. Les modifications y apparaissent environ une minute après l'enregistrement.

Les parties, mandats, immeubles, bâtiments et objets ne sont jamais supprimés, seulement archivés ; seule une saisie erronée peut être supprimée, avec le rôle **atrion Administrator**, dans l'interface web et via l'interface (`delete_mistake`). Vous archivez aussi un contact dont vous n'avez plus besoin. **Supprimer** le retire définitivement ; cela ne fonctionne que tant que rien n'y renvoie, par exemple aucune affiliation et aucune relation. Si quelque chose empêche l'archivage, atrion indique tous les motifs en une fois dans une liste numérotée, aussi avec le bouton **Archiver** sous **Actions** dans une liste et via l'interface.

Tout ce que vous faites dans l'interface, les programmes connectés et les assistants d'IA peuvent le faire de la même façon via l'[API atrion](../../api/atrion_api.md), avec les mêmes règles et les mêmes droits.

## Paramètres

Les paramètres métier, par exemple la numérotation, figurent sous **Gérance › Paramètres**, voir [Paramètres](atrion_settings.md). L'entreprise qui gère est l'entreprise principale de la base de données. La durée de conservation d'un mandat figure dans le mandat (10 ans par défaut).

La **Vue carte** des contacts est désactivée. Une personne ayant les droits d'administration dans Odoo l'active sous **Paramètres**, dans la section des contacts, pour tout le monde à la fois. Le navigateur envoie alors les adresses des contacts affichés, donc aussi celles des locataires, à OpenStreetMap (nominatim.openstreetmap.org), avec un jeton Mapbox à Mapbox (api.mapbox.com). Vérifiez d'abord si vous y êtes autorisés.

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | Consulter, créer et modifier des mandats, des parties, des contacts et le parc immobilier, archiver des contacts et des parties, corriger des saisies erronées avec une note, demander l'activation d'un mandat ou d'un immeuble, affecter des équipes à un mandat, consulter les **Registres** sous **Données de base**, [exporter](../im-alltag/daten-austauschen/exportieren.md) des listes ; voit les mandats de ses propres équipes (voir [Autorisations](../administration/berechtigungen/index.md)) et ceux qu'elle a ouverts tant qu'ils sont en brouillon |
| **atrion Administrator** | En plus activer, résilier, archiver et réactiver des mandats, terminer des immeubles, retirer ce qui a été saisi par erreur avec **Supprimer la saisie erronée**, par exemple des mandats en brouillon, des parties, des baux, des hypothèques et des dérogations de clés, tenir à jour les gérances, les équipes, les [paramètres](atrion_settings.md) et les données de base, saisir à la main l'[indice des prix à la consommation et le taux d'intérêt de référence](../stammdaten/l10n_ch_rent_index.md), [confirmer les comptes bancaires des mandats](../datenqualitaet/index.md#confirmer-les-comptes-bancaires-des-mandats), [saisir les prix de l'IA et clôturer ses mois](../administration/ki/ki-kosten.md), régler et lancer les contrôles de données et utiliser les apps **Autorisations**, **API** et **MCP**, avec leurs appels dans le journal d'audit ; voit tous les mandats |

Les mandats que quelqu'un voit dépendent uniquement de ces droits, pas du sélecteur de sociétés en haut à droite. Un mandat choisi là ne pose que le filtre **Mandats choisis** dans les listes **Contacts**, **Parties**, **Mandats**, **Immeubles**, **Bâtiments**, **Objets**, **Propriétaires des objets** et **Constats**. Retirez-le dans la recherche pour tout voir de vos mandats ; si seule la société de gérance est choisie en haut à droite, ou si toutes les entrées sont cochées, les listes s'ouvrent sans lui et montrent tout. Contacts et parties restent un carnet d'adresses commun : un nouveau contact sans mandat apparaît dès que vous retirez le filtre. Le filtre **Sans mandat** montre les contacts qui n'appartiennent à aucun mandat.

Vous définissez le rôle sous [Définir les droits d'accès](../administration/zugriffsrechte-setzen.md), dans la section **atrion**. Avec atrion, le compte de l'administration reçoit aussi **Audit : Administration**, afin de voir tout l'audit avec sa configuration. Les données personnelles comme la date de naissance ou la nationalité ne sont visibles que pour les personnes disposant du droit correspondant.
