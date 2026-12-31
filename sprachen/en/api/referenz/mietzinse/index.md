---
description: "atrion API reference: Rents. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Rents

Target rents of the units, the reference interest rate and the consumer price index.

<div class="atrion-karten" markdown>
[**target_rent_create_from_leases** `POST /op/target_rent.create_from_leases` Takes the rents of today's leases over as target rents from today on, up to 500 units in one go, all or none.](target_rent_create_from_leases.md)
[**target_rent_create_many** `POST /op/target_rent.create_many` Creates up to 500 target rents in one go, all or none, e.g. those of a property or of a takeover from another system.](target_rent_create_many.md)
[**target_rent_preview_from_leases** `POST /op/target_rent.preview_from_leases` Shows which target rents target_rent.create_from_leases would create, and which units it leaves as they are and why.](target_rent_preview_from_leases.md)
[**target_rent_search** `GET /target_rents` Searches target rents by filter, free text and sort.](target_rent_search.md)
[**target_rent_create** `POST /target_rents` Creates a target rent.](target_rent_create.md)
[**target_rent_read** `GET /target_rents/{id}` Reads one target rent by its id with all fields the API shows.](target_rent_read.md)
[**target_rent_correct** `POST /target_rents/{id}/correct` Corrects the dates or amounts of a target rent captured wrongly, with a required note.](target_rent_correct.md)
[**target_rent_delete_mistake** `POST /target_rents/{id}/delete_mistake` Deletes a target rent captured by mistake, for good: nothing refers to a target rent.](target_rent_delete_mistake.md)
[**target_rent_end** `POST /target_rents/{id}/end` Ends a target rent without a new one, e.g. when the unit is used by its owner.](target_rent_end.md)
[**reference_rate_search** `GET /reference_rates` Searches reference rates by filter, free text and sort.](reference_rate_search.md)
[**reference_rate_create** `POST /reference_rates` Creates a mortgage reference interest rate.](reference_rate_create.md)
[**reference_rate_read** `GET /reference_rates/{id}` Reads one mortgage reference interest rate by its id with all fields the API shows.](reference_rate_read.md)
[**reference_rate_update** `PATCH /reference_rates/{id}` Changes fields of a mortgage reference interest rate.](reference_rate_update.md)
[**reference_rate_archive** `POST /reference_rates/{id}/archive` Archives a mortgage reference interest rate.](reference_rate_archive.md)
[**price_index_search** `GET /price_indexes` Searches price indexes by filter, free text and sort.](price_index_search.md)
[**price_index_create** `POST /price_indexes` Creates a consumer price index (LIK).](price_index_create.md)
[**price_index_read** `GET /price_indexes/{id}` Reads one consumer price index (LIK) by its id with all fields the API shows.](price_index_read.md)
[**price_index_update** `PATCH /price_indexes/{id}` Changes fields of a consumer price index (LIK).](price_index_update.md)
[**price_index_archive** `POST /price_indexes/{id}/archive` Archives a consumer price index (LIK).](price_index_archive.md)
</div>
