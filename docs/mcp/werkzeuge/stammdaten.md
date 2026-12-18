---
description: "MCP-Werkzeuge von atrion für Stammdaten: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Stammdaten

Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `bank_read` | lesend | atrion User | Liest eine Bank des Bankenstamms über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | lesend | atrion User | Sucht Banken des Bankenstamms nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `building_archive` | schreibend | atrion Administrator | Archives a building. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | schreibend | atrion User | Creates a building. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | schreibend | atrion User | Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | lesend | atrion User | Reads one building by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | lesend | atrion User | Searches buildings by filter, free text and sort. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | schreibend | atrion User | Changes fields of a building. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | schreibend | atrion User | Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `bank_lookup_iban` | lesend | atrion User | Findet die Bank einer Schweizer oder Liechtensteiner IBAN im Bankenstamm von SIX: den Eintrag ihrer IID, die Bank, deren Angaben gelten (die Nachfolgerin einer fusionierten Bank, die Inhaberin einer QR-IID), und einen Hinweis für QR-IBAN sowie fusionierte, ungültige und unbekannte Banken. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lesend | atrion User | Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, Bezeichnungen auf Deutsch, Französisch, Italienisch und Englisch, Position und Aktiv-Kennzeichen. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `zefix_lookup` | lesend | atrion User | Die Angaben eines ZEFIX-Eintrags nach seiner UID, mit der Rechtsdomiziladresse. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lesend | atrion User | Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | schreibend | atrion Administrator | Archiviert eine Branche oder einen Beruf. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | schreibend | atrion Administrator | Legt eine Branche oder einen Beruf an. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lesend | atrion User | Liest eine Branche oder einen Beruf über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lesend | atrion User | Sucht Branchen und Berufe nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | schreibend | atrion Administrator | Ändert Felder der Branche oder des Berufs. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | lesend | atrion User | Liest eine Gemeinde über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lesend | atrion User | Sucht Gemeinden nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | schreibend | atrion User | Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | lesend | atrion User | Reads one occupancy by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | lesend | atrion User | Searches occupancies by filter, free text and sort. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | schreibend | atrion Administrator | Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | schreibend | atrion User | Creates a ownership. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | schreibend | atrion User | Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | lesend | atrion User | Reads one ownership by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | lesend | atrion User | Searches ownerships by filter, free text and sort. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `postal_code_read` | lesend | atrion User | Liest eine Postleitzahl über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lesend | atrion User | Sucht Postleitzahlen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | schreibend | atrion User | Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | lesend | atrion User | The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_take` | schreibend | atrion User | Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | schreibend | atrion Administrator | Activates a property in draft: its mandate is active and its address complete. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | schreibend | atrion Administrator | Archives a property. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | schreibend | atrion User | Creates a property. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | schreibend | atrion Administrator | Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | lesend | atrion User | Reads one property by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | lesend | atrion User | Searches properties by filter, free text and sort. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | schreibend | atrion User | Changes fields of a property. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `occupancy_split_vacancy` | schreibend | atrion User | Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | schreibend | atrion Administrator | Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | schreibend | atrion User | Creates a unit. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | schreibend | atrion User | Creates up to 500 units in one go, all or none, e.g. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | lesend | atrion User | Reads one unit by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | lesend | atrion User | Searches units by filter, free text and sort. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | schreibend | atrion User | Changes fields of a unit. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
