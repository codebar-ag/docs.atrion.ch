---
description: "atrion MCP tools for Master data: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Master data

The selection lists. Locked lists are only available for reading through REST. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `bank_read` | reading | atrion User | Reads one bank of the bank master by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | reading | atrion User | Searches banks by filter, free text and sort. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `building_archive` | writing | atrion Administrator | Archives a building. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | writing | atrion User | Creates a building. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | writing | atrion User | Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | reading | atrion User | Reads one building by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | reading | atrion User | Searches buildings by filter, free text and sort. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | writing | atrion User | Changes fields of a building. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | writing | atrion User | Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `document_type_read` | reading | atrion User | Reads one document type by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | reading | atrion User | Searches document types by filter, free text and sort. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `address_check` | reading | atrion User | Checks addresses against the street directory of Swiss Post: postcode, street and house number, tolerant of abbreviations (Str., St.), accents and small typos, with the spelling Swiss Post uses. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | reading | atrion User | Finds the bank of a Swiss or Liechtenstein IBAN in the SIX bank master: the entry of its IID, the bank whose details apply (the successor of a merged bank, the owner of a QR-IID) and a notice for QR-IBANs, merged, invalid and unknown banks. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | reading | atrion User | Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | reading | atrion User | The two figures a rent in Switzerland is based on, for one day: the mortgage reference interest rate in force and the last published consumer price index. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | reading | atrion User | The details of one ZEFIX entry by its UID, with the legal address. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | reading | atrion User | Searches ZEFIX, the central business name index of the Swiss commercial registers, by name or UID. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | writing | atrion Administrator | Archives an industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | writing | atrion Administrator | Creates an industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | reading | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | reading | atrion User | Searches master industries by filter, free text and sort. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | writing | atrion Administrator | Changes fields of an industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | reading | atrion User | Reads one municipality by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | reading | atrion User | Searches municipalities by filter, free text and sort. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | writing | atrion User | Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | reading | atrion User | Reads one occupancy by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | reading | atrion User | Searches occupancies by filter, free text and sort. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | writing | atrion Administrator | Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | writing | atrion User | Creates an ownership. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | writing | atrion User | Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | reading | atrion User | Reads one ownership by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | reading | atrion User | Searches ownerships by filter, free text and sort. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `communication_normalize` | reading | atrion User | Formats and checks phone numbers and email addresses exactly like atrion does when a contact saves them: numbers in E.164 by the country, email addresses in lower case. ([REST](../../api/referenz/stammdaten/communication_normalize.md)) |
| `postal_code_read` | reading | atrion User | Reads one postal code by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | reading | atrion User | Searches postal codes by filter, free text and sort. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | writing | atrion User | Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | reading | atrion User | The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_search` | reading | atrion User | Searches the federal register of buildings and dwellings (GWR) by EGID, or by street, number and postcode, also for a building atrion does not have; changes nothing. ([REST](../../api/referenz/stammdaten/gwr_search.md)) |
| `gwr_take` | writing | atrion User | Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | writing | atrion Administrator | Activates a property in draft: its mandate is active and its address complete. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | writing | atrion Administrator | Archives a property. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | writing | atrion User | Creates a property. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | writing | atrion Administrator | Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | reading | atrion User | Reads one property by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | reading | atrion User | Searches properties by filter, free text and sort. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | writing | atrion User | Changes fields of a property. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `property_vat_share` | reading | atrion User | Opted share of a property on a key date for the input tax, by area and by net rent. ([REST](../../api/referenz/stammdaten/property_vat_share.md)) |
| `street_read` | reading | atrion User | Reads one street of Swiss Post by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | reading | atrion User | Searches streets by filter, free text and sort. ([REST](../../api/referenz/stammdaten/street_search.md)) |
| `occupancy_split_vacancy` | writing | atrion User | Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | writing | atrion Administrator | Archives a unit from a day with a reason: its occupancy ends the day before and its status is ended. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | writing | atrion User | Creates a unit. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | writing | atrion User | Creates up to 500 units in one go, all or none, e.g. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | reading | atrion User | Reads one unit by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | reading | atrion User | Searches units by filter, free text and sort. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | writing | atrion User | Changes fields of a unit. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
| `unit_ownership_correct` | writing | atrion Administrator | Corrects share, dates or end reason of the ownership of a unit captured wrongly, with a required note. ([REST](../../api/referenz/stammdaten/unit_ownership_correct.md)) |
| `unit_ownership_create` | writing | atrion User | Creates an owner of a unit. ([REST](../../api/referenz/stammdaten/unit_ownership_create.md)) |
| `unit_ownership_end` | writing | atrion User | Changes the owner of a condominium unit: ends the ownership on a day with a reason, optionally with the successor from the next day. ([REST](../../api/referenz/stammdaten/unit_ownership_end.md)) |
| `unit_ownership_read` | reading | atrion User | Reads one owner of a unit by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/unit_ownership_read.md)) |
| `unit_ownership_search` | reading | atrion User | Searches unit ownerships by filter, free text and sort. ([REST](../../api/referenz/stammdaten/unit_ownership_search.md)) |
