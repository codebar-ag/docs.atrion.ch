---
description: "atrion API reference: Portfolio. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Portfolio

Properties, buildings and units with occupancy and ownership, and the comparison with the GWR.

<div class="atrion-karten" markdown>
[**property_search** `GET /properties` Searches properties by filter, free text and sort.](property_search.md)
[**property_create** `POST /properties` Creates a property.](property_create.md)
[**property_read** `GET /properties/{id}` Reads one property by its id with all fields the API shows.](property_read.md)
[**property_update** `PATCH /properties/{id}` Changes fields of a property.](property_update.md)
[**property_activate** `POST /properties/{id}/activate` Activates a property in draft: its mandate is active and its address complete.](property_activate.md)
[**property_archive** `POST /properties/{id}/archive` Archives a property.](property_archive.md)
[**property_delete_mistake** `POST /properties/{id}/delete_mistake` Deletes a property captured by mistake, for good: only a draft without bookings, with its buildings, units, owners and analytic account.](property_delete_mistake.md)
[**property_end** `POST /properties/{id}/end` Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day; an end that lies ahead is recorded until then.](property_end.md)
[**property_reactivate** `POST /properties/{id}/reactivate` Takes back the end of a property that is not archived, also one that lies ahead: it is in draft or active as before, with its ownership, occupancy and target rents, and the leases handed over run on as they were.](property_reactivate.md)
[**property_request_activation** `POST /properties/{id}/request_activation` Asks the administrators responsible for its teams, otherwise every one, to check and activate a property in draft: a to-do for each.](property_request_activation.md)
[**property_vat_share** `POST /properties/{id}/vat_share` Opted share of a property on a key date for the input tax, by area and by net rent.](property_vat_share.md)
[**building_search** `GET /buildings` Searches buildings by filter, free text and sort.](building_search.md)
[**building_create** `POST /buildings` Creates a building.](building_create.md)
[**building_read** `GET /buildings/{id}` Reads one building by its id with all fields the API shows.](building_read.md)
[**building_update** `PATCH /buildings/{id}` Changes fields of a building.](building_update.md)
[**building_archive** `POST /buildings/{id}/archive` Archives a building.](building_archive.md)
[**building_gwr_lookup** `POST /buildings/{id}/gwr_lookup` Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode.](building_gwr_lookup.md)
[**unit_gwr_suggest** `POST /buildings/{id}/gwr_suggest` Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number.](unit_gwr_suggest.md)
[**unit_create_many** `POST /op/unit.create_many` Creates up to 500 units in one go, all or none, e.g. a new building with its apartments and parking spaces.](unit_create_many.md)
[**unit_search** `GET /units` Searches units by filter, free text and sort.](unit_search.md)
[**unit_create** `POST /units` Creates a unit.](unit_create.md)
[**unit_read** `GET /units/{id}` Reads one unit by its id with all fields the API shows.](unit_read.md)
[**unit_update** `PATCH /units/{id}` Changes fields of a unit.](unit_update.md)
[**unit_archive** `POST /units/{id}/archive` Archives a unit with its last day and a reason: its occupancy ends that day and its status is ended.](unit_archive.md)
[**occupancy_split_vacancy** `POST /units/{id}/split_vacancy` Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts.](occupancy_split_vacancy.md)
[**occupancy_search** `GET /occupancies` Searches occupancies by filter, free text and sort.](occupancy_search.md)
[**occupancy_read** `GET /occupancies/{id}` Reads one occupancy by its id with all fields the API shows.](occupancy_read.md)
[**occupancy_correct** `POST /occupancies/{id}/correct` Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history.](occupancy_correct.md)
[**ownership_search** `GET /ownerships` Searches ownerships by filter, free text and sort.](ownership_search.md)
[**ownership_create** `POST /ownerships` Creates an ownership.](ownership_create.md)
[**ownership_read** `GET /ownerships/{id}` Reads one ownership by its id with all fields the API shows.](ownership_read.md)
[**ownership_correct** `POST /ownerships/{id}/correct` Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note.](ownership_correct.md)
[**ownership_end** `POST /ownerships/{id}/end` Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day.](ownership_end.md)
[**unit_ownership_search** `GET /unit_ownerships` Searches unit ownerships by filter, free text and sort.](unit_ownership_search.md)
[**unit_ownership_create** `POST /unit_ownerships` Creates an owner of a unit.](unit_ownership_create.md)
[**unit_ownership_read** `GET /unit_ownerships/{id}` Reads one owner of a unit by its id with all fields the API shows.](unit_ownership_read.md)
[**unit_ownership_correct** `POST /unit_ownerships/{id}/correct` Corrects share, dates, end reason or whether the owner lives there, of the ownership of a unit captured wrongly, with a required note.](unit_ownership_correct.md)
[**unit_ownership_end** `POST /unit_ownerships/{id}/end` Changes the owner of a condominium unit: ends the ownership on a day with a reason, optionally with the successor from the next day.](unit_ownership_end.md)
[**gwr_missing** `POST /op/gwr.missing` The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest.](gwr_missing.md)
[**gwr_search** `POST /op/gwr.search` Searches the federal register of buildings and dwellings (GWR) by EGID, or by street, number and postcode, also for a building atrion does not have; changes nothing.](gwr_search.md)
[**gwr_take** `POST /op/gwr.take` Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest.](gwr_take.md)
</div>
