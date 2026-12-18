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
| `building_archive` | écriture | atrion Administrator | Archives a building. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | écriture | atrion User | Creates a building. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | écriture | atrion User | Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | lecture | atrion User | Reads one building by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | lecture | atrion User | Searches buildings by filter, free text and sort. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | écriture | atrion User | Changes fields of a building. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | écriture | atrion User | Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `bank_lookup_iban` | lecture | atrion User | Trouve la banque d'un IBAN suisse ou liechtensteinois dans le répertoire des banques de SIX : l'entrée de son IID, la banque dont les données s'appliquent (la successeure d'une banque fusionnée, la titulaire d'un QR-IID) et un avis pour les QR-IBAN et les banques fusionnées, non valables ou inconnues. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lecture | atrion User | Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec id, code, libellés en allemand, français, italien et anglais, position et indicateur actif. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `zefix_lookup` | lecture | atrion User | Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lecture | atrion User | Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou IDE. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | écriture | atrion Administrator | Archive une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | écriture | atrion Administrator | Crée une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lecture | atrion User | Lit une branche ou profession par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lecture | atrion User | Recherche les branches et professions par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | écriture | atrion Administrator | Modifie des champs de la branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | lecture | atrion User | Lit une commune par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lecture | atrion User | Recherche les communes par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | écriture | atrion User | Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | lecture | atrion User | Reads one occupancy by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | lecture | atrion User | Searches occupancies by filter, free text and sort. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | écriture | atrion Administrator | Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | écriture | atrion User | Creates a ownership. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | écriture | atrion User | Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | lecture | atrion User | Reads one ownership by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | lecture | atrion User | Searches ownerships by filter, free text and sort. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `postal_code_read` | lecture | atrion User | Lit un numéro postal par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lecture | atrion User | Recherche les numéros postaux par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | écriture | atrion User | Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | lecture | atrion User | The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_take` | écriture | atrion User | Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | écriture | atrion Administrator | Activates a property in draft: its mandate is active and its address complete. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | écriture | atrion Administrator | Archives a property. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | écriture | atrion User | Creates a property. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | écriture | atrion Administrator | Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | lecture | atrion User | Reads one property by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | lecture | atrion User | Searches properties by filter, free text and sort. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | écriture | atrion User | Changes fields of a property. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `occupancy_split_vacancy` | écriture | atrion User | Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | écriture | atrion Administrator | Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | écriture | atrion User | Creates a unit. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | écriture | atrion User | Creates up to 500 units in one go, all or none, e.g. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | lecture | atrion User | Reads one unit by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | lecture | atrion User | Searches units by filter, free text and sort. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | écriture | atrion User | Changes fields of a unit. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
