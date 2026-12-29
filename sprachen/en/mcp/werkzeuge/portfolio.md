---
description: "atrion MCP tools for Portfolio: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Portfolio

Properties, buildings and units with occupancy and ownership, and the comparison with the GWR. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `property_activate` | writing | atrion Administrator | Activates a property in draft: its mandate is active and its address complete. ([REST](../../api/referenz/portfolio/property_activate.md)) |
| `property_archive` | writing | atrion Administrator | Archives a property. ([REST](../../api/referenz/portfolio/property_archive.md)) |
| `property_create` | writing | atrion User | Creates a property. ([REST](../../api/referenz/portfolio/property_create.md)) |
| `property_delete_mistake` | writing | atrion Administrator | Deletes a property captured by mistake, for good: only a draft without bookings, with its buildings, units, owners and analytic account. ([REST](../../api/referenz/portfolio/property_delete_mistake.md)) |
| `property_end` | writing | atrion Administrator | Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day; an end that lies ahead is recorded until then. ([REST](../../api/referenz/portfolio/property_end.md)) |
| `property_reactivate` | writing | atrion Administrator | Takes back the end of a property that is not archived, also one that lies ahead: it is in draft or active as before, with its ownership, occupancy and target rents, and the leases handed over run on as they were. ([REST](../../api/referenz/portfolio/property_reactivate.md)) |
| `property_read` | reading | atrion User | Reads one property by its id with all fields the API shows. ([REST](../../api/referenz/portfolio/property_read.md)) |
| `property_request_activation` | writing | atrion User | Asks the administrators responsible for its teams, otherwise every one, to check and activate a property in draft: a to-do for each. ([REST](../../api/referenz/portfolio/property_request_activation.md)) |
| `property_search` | reading | atrion User | Searches properties by filter, free text and sort. ([REST](../../api/referenz/portfolio/property_search.md)) |
| `property_update` | writing | atrion User | Changes fields of a property. ([REST](../../api/referenz/portfolio/property_update.md)) |
| `property_vat_share` | reading | atrion User | Opted share of a property on a key date for the input tax, by area and by net rent. ([REST](../../api/referenz/portfolio/property_vat_share.md)) |
| `building_archive` | writing | atrion Administrator | Archives a building. ([REST](../../api/referenz/portfolio/building_archive.md)) |
| `building_create` | writing | atrion User | Creates a building. ([REST](../../api/referenz/portfolio/building_create.md)) |
| `building_gwr_lookup` | writing | atrion User | Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. ([REST](../../api/referenz/portfolio/building_gwr_lookup.md)) |
| `building_read` | reading | atrion User | Reads one building by its id with all fields the API shows. ([REST](../../api/referenz/portfolio/building_read.md)) |
| `building_search` | reading | atrion User | Searches buildings by filter, free text and sort. ([REST](../../api/referenz/portfolio/building_search.md)) |
| `building_update` | writing | atrion User | Changes fields of a building. ([REST](../../api/referenz/portfolio/building_update.md)) |
| `unit_gwr_suggest` | writing | atrion User | Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. ([REST](../../api/referenz/portfolio/unit_gwr_suggest.md)) |
| `occupancy_split_vacancy` | writing | atrion User | Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. ([REST](../../api/referenz/portfolio/occupancy_split_vacancy.md)) |
| `unit_archive` | writing | atrion Administrator | Archives a unit with its last day and a reason: its occupancy ends that day and its status is ended. ([REST](../../api/referenz/portfolio/unit_archive.md)) |
| `unit_create` | writing | atrion User | Creates a unit. ([REST](../../api/referenz/portfolio/unit_create.md)) |
| `unit_create_many` | writing | atrion User | Creates up to 500 units in one go, all or none, e.g. a new building with its apartments and parking spaces. ([REST](../../api/referenz/portfolio/unit_create_many.md)) |
| `unit_read` | reading | atrion User | Reads one unit by its id with all fields the API shows. ([REST](../../api/referenz/portfolio/unit_read.md)) |
| `unit_search` | reading | atrion User | Searches units by filter, free text and sort. ([REST](../../api/referenz/portfolio/unit_search.md)) |
| `unit_update` | writing | atrion User | Changes fields of a unit. ([REST](../../api/referenz/portfolio/unit_update.md)) |
| `occupancy_correct` | writing | atrion User | Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. ([REST](../../api/referenz/portfolio/occupancy_correct.md)) |
| `occupancy_read` | reading | atrion User | Reads one occupancy by its id with all fields the API shows. ([REST](../../api/referenz/portfolio/occupancy_read.md)) |
| `occupancy_search` | reading | atrion User | Searches occupancies by filter, free text and sort. ([REST](../../api/referenz/portfolio/occupancy_search.md)) |
| `ownership_correct` | writing | atrion User | Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note. ([REST](../../api/referenz/portfolio/ownership_correct.md)) |
| `ownership_create` | writing | atrion User | Creates an ownership. ([REST](../../api/referenz/portfolio/ownership_create.md)) |
| `ownership_end` | writing | atrion User | Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. ([REST](../../api/referenz/portfolio/ownership_end.md)) |
| `ownership_read` | reading | atrion User | Reads one ownership by its id with all fields the API shows. ([REST](../../api/referenz/portfolio/ownership_read.md)) |
| `ownership_search` | reading | atrion User | Searches ownerships by filter, free text and sort. ([REST](../../api/referenz/portfolio/ownership_search.md)) |
| `unit_ownership_correct` | writing | atrion User | Corrects share, dates, end reason or whether the owner lives there, of the ownership of a unit captured wrongly, with a required note. ([REST](../../api/referenz/portfolio/unit_ownership_correct.md)) |
| `unit_ownership_create` | writing | atrion User | Creates an owner of a unit. ([REST](../../api/referenz/portfolio/unit_ownership_create.md)) |
| `unit_ownership_end` | writing | atrion User | Changes the owner of a condominium unit: ends the ownership on a day with a reason, optionally with the successor from the next day. ([REST](../../api/referenz/portfolio/unit_ownership_end.md)) |
| `unit_ownership_read` | reading | atrion User | Reads one owner of a unit by its id with all fields the API shows. ([REST](../../api/referenz/portfolio/unit_ownership_read.md)) |
| `unit_ownership_search` | reading | atrion User | Searches unit ownerships by filter, free text and sort. ([REST](../../api/referenz/portfolio/unit_ownership_search.md)) |
| `gwr_missing` | reading | atrion User | The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_missing.md)) |
| `gwr_search` | reading | atrion User | Searches the federal register of buildings and dwellings (GWR) by EGID, or by street, number and postcode, also for a building atrion does not have; changes nothing. ([REST](../../api/referenz/portfolio/gwr_search.md)) |
| `gwr_take` | writing | atrion User | Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_take.md)) |
