---
description: "Outils MCP d'atrion pour Données de base : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Données de base

Les listes de sélection. Les listes verrouillées ne sont disponibles qu'en lecture via REST. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `bank_read` | lecture | atrion User | Lit une banque du répertoire des banques par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | lecture | atrion User | Recherche les banques du répertoire des banques par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `building_archive` | écriture | atrion Administrator | Archive un bâtiment. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | écriture | atrion User | Crée un bâtiment. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | écriture | atrion User | Recherche un bâtiment dans le registre fédéral des bâtiments et des logements (RegBL) : par son EGID s'il est défini, sinon par rue, numéro et NPA. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | lecture | atrion User | Lit un bâtiment par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | lecture | atrion User | Recherche les bâtiments par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | écriture | atrion User | Modifie des champs du bâtiment. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | écriture | atrion User | Propose l'EWID des objets d'un bâtiment dont le type a un EWID et qui n'en ont pas encore : les logements du RegBL pour l'EGID du bâtiment sont comparés à chaque objet selon l'étage, les pièces, la surface (±5 %) et le numéro de logement. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `document_type_read` | lecture | atrion User | Lit un type de document par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | lecture | atrion User | Recherche les types de documents par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `address_check` | lecture | atrion User | Vérifie des adresses dans le répertoire des rues de la Poste : NPA, rue et numéro, en tolérant les abréviations (Str., St.), les accents et les petites fautes de frappe, avec l'orthographe de la Poste. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | lecture | atrion User | Trouve la banque d'un IBAN suisse ou liechtensteinois dans le répertoire des banques de SIX : l'entrée de son IID, la banque dont les données s'appliquent (la successeure d'une banque fusionnée, la titulaire d'un QR-IID) et un avis pour les QR-IBAN et les banques fusionnées, non valables ou inconnues. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lecture | atrion User | Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec id, code, libellés en allemand, français, italien et anglais, position et indicateur actif. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | lecture | atrion User | Les deux chiffres sur lesquels repose un loyer en Suisse, pour un jour : le taux d'intérêt de référence en vigueur et le dernier indice des prix à la consommation publié. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | lecture | atrion User | Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lecture | atrion User | Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou IDE. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | écriture | atrion Administrator | Archive une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | écriture | atrion Administrator | Crée une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lecture | atrion User | Lit une branche ou profession par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lecture | atrion User | Recherche les branches et professions par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | écriture | atrion Administrator | Modifie des champs de la branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | lecture | atrion User | Lit une commune par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lecture | atrion User | Recherche les communes par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | écriture | atrion User | Corrige le motif, le début, la fin prévue ou « disponible dès » d'une vacance saisie par erreur, avec une note obligatoire pour son historique. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | lecture | atrion User | Lit une occupation par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | lecture | atrion User | Recherche les occupations par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | écriture | atrion Administrator | Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, avec une note obligatoire. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | écriture | atrion User | Crée une propriété. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | écriture | atrion User | Termine une propriété à un jour donné avec un motif, pour une vente ou une succession, au besoin avec le successeur dès le lendemain. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | lecture | atrion User | Lit une propriété par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | lecture | atrion User | Recherche les propriétés par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `communication_normalize` | lecture | atrion User | Formate et vérifie les numéros de téléphone et les adresses e-mail exactement comme atrion le fait lorsqu'un contact les enregistre : les numéros en E.164 selon le pays, les adresses e-mail en minuscules. ([REST](../../api/referenz/stammdaten/communication_normalize.md)) |
| `postal_code_read` | lecture | atrion User | Lit un numéro postal par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lecture | atrion User | Recherche les numéros postaux par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | écriture | atrion User | Écarte une proposition RegBL de la liste de contrôle qui ne convient pas ; le bâtiment ou l'objet reste sur la liste sans proposition jusqu'à une nouvelle recherche. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | lecture | atrion User | La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (lorsque leur type en a un) des immeubles en brouillon ou actifs, chacun avec sa proposition ouverte issue de building.gwr_lookup ou unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_search` | lecture | atrion User | Recherche dans le Registre fédéral des bâtiments et des logements (RegBL) par EGID ou par rue, numéro et NPA, aussi pour un bâtiment qu'atrion n'a pas encore ; ne modifie rien. ([REST](../../api/referenz/stammdaten/gwr_search.md)) |
| `gwr_take` | écriture | atrion User | Reprend une proposition RegBL de la liste de contrôle : pour un bâtiment l'EGID, l'année de construction et les étages comme building.gwr_lookup, pour un objet l'EWID et ses numéros de logement vides comme unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | écriture | atrion Administrator | Active un immeuble en brouillon : son mandat est actif et son adresse complète. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | écriture | atrion Administrator | Archive un immeuble. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | écriture | atrion User | Crée un immeuble. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | écriture | atrion Administrator | Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa propriété se terminent le même jour. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | lecture | atrion User | Lit un immeuble par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | lecture | atrion User | Recherche les immeubles par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | écriture | atrion User | Modifie des champs de l'immeuble. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `property_vat_share` | lecture | atrion User | Part soumise à l'option d'un immeuble à une date de référence pour l'impôt préalable, selon la surface et selon le loyer net. ([REST](../../api/referenz/stammdaten/property_vat_share.md)) |
| `street_read` | lecture | atrion User | Lit une rue de la Poste par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | lecture | atrion User | Recherche des rues par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/street_search.md)) |
| `occupancy_split_vacancy` | écriture | atrion User | Modifie la vacance d'un objet à partir d'un jour : la vacance de ce jour se termine la veille et une nouvelle commence avec le nouveau motif. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | écriture | atrion Administrator | Archive un objet à partir d'un jour avec un motif : son occupation se termine la veille et son statut est terminé. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | écriture | atrion User | Crée un objet. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | écriture | atrion User | Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | lecture | atrion User | Lit un objet par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | lecture | atrion User | Recherche les objets par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | écriture | atrion User | Modifie des champs de l'objet. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
| `unit_ownership_correct` | écriture | atrion Administrator | Corrige la part, les dates ou le motif de fin d'une propriété d'objet saisie de façon erronée, avec une note obligatoire. ([REST](../../api/referenz/stammdaten/unit_ownership_correct.md)) |
| `unit_ownership_create` | écriture | atrion User | Crée un propriétaire d'un objet. ([REST](../../api/referenz/stammdaten/unit_ownership_create.md)) |
| `unit_ownership_end` | écriture | atrion User | Change le propriétaire d'un objet en propriété par étages : termine la propriété à une date avec un motif, éventuellement avec le successeur dès le lendemain. ([REST](../../api/referenz/stammdaten/unit_ownership_end.md)) |
| `unit_ownership_read` | lecture | atrion User | Lit un propriétaire d'un objet par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/unit_ownership_read.md)) |
| `unit_ownership_search` | lecture | atrion User | Recherche les propriétaires des objets par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/unit_ownership_search.md)) |
