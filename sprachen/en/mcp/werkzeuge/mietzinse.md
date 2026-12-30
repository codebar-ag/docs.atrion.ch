---
description: "atrion MCP tools for Rents: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Rents

Target rents of the units, the reference interest rate and the consumer price index. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `target_rent_correct` | writing | atrion User | Corrects the dates or amounts of a target rent captured wrongly, with a required note. ([REST](../../api/referenz/mietzinse/target_rent_correct.md)) |
| `target_rent_create` | writing | atrion User | Creates a target rent. ([REST](../../api/referenz/mietzinse/target_rent_create.md)) |
| `target_rent_create_from_leases` | writing | atrion User | Takes the rents of today's leases over as target rents from today on, up to 500 units in one go, all or none. ([REST](../../api/referenz/mietzinse/target_rent_create_from_leases.md)) |
| `target_rent_create_many` | writing | atrion User | Creates up to 500 target rents in one go, all or none, e.g. those of a property or of a takeover from another system. ([REST](../../api/referenz/mietzinse/target_rent_create_many.md)) |
| `target_rent_delete_mistake` | writing | atrion Administrator | Deletes a target rent captured by mistake, for good: nothing refers to a target rent. ([REST](../../api/referenz/mietzinse/target_rent_delete_mistake.md)) |
| `target_rent_end` | writing | atrion User | Ends a target rent without a new one, e.g. when the unit is used by its owner. ([REST](../../api/referenz/mietzinse/target_rent_end.md)) |
| `target_rent_preview_from_leases` | reading | atrion User | Shows which target rents target_rent.create_from_leases would create, and which units it leaves as they are and why. ([REST](../../api/referenz/mietzinse/target_rent_preview_from_leases.md)) |
| `target_rent_read` | reading | atrion User | Reads one target rent by its id with all fields the API shows. ([REST](../../api/referenz/mietzinse/target_rent_read.md)) |
| `target_rent_search` | reading | atrion User | Searches target rents by filter, free text and sort. ([REST](../../api/referenz/mietzinse/target_rent_search.md)) |
| `reference_rate_archive` | writing | atrion Administrator | Archives a mortgage reference interest rate. ([REST](../../api/referenz/mietzinse/reference_rate_archive.md)) |
| `reference_rate_create` | writing | atrion Administrator | Creates a mortgage reference interest rate. ([REST](../../api/referenz/mietzinse/reference_rate_create.md)) |
| `reference_rate_read` | reading | atrion User | Reads one mortgage reference interest rate by its id with all fields the API shows. ([REST](../../api/referenz/mietzinse/reference_rate_read.md)) |
| `reference_rate_search` | reading | atrion User | Searches reference rates by filter, free text and sort. ([REST](../../api/referenz/mietzinse/reference_rate_search.md)) |
| `reference_rate_update` | writing | atrion Administrator | Changes fields of a mortgage reference interest rate. ([REST](../../api/referenz/mietzinse/reference_rate_update.md)) |
| `price_index_archive` | writing | atrion Administrator | Archives a consumer price index (LIK). ([REST](../../api/referenz/mietzinse/price_index_archive.md)) |
| `price_index_create` | writing | atrion Administrator | Creates a consumer price index (LIK). ([REST](../../api/referenz/mietzinse/price_index_create.md)) |
| `price_index_read` | reading | atrion User | Reads one consumer price index (LIK) by its id with all fields the API shows. ([REST](../../api/referenz/mietzinse/price_index_read.md)) |
| `price_index_search` | reading | atrion User | Searches price indexes by filter, free text and sort. ([REST](../../api/referenz/mietzinse/price_index_search.md)) |
| `price_index_update` | writing | atrion Administrator | Changes fields of a consumer price index (LIK). ([REST](../../api/referenz/mietzinse/price_index_update.md)) |
