---
description: "atrion MCP tools for Mandates: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandates

Create, search and change mandates and take them through their life cycle. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `mandate_activate` | writing | atrion Administrator | Activates a mandate in draft after checking its basic data (name, address, start). ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | writing | atrion Administrator | Archives a mandate. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | writing | atrion User | Creates a mandate. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_delete_mistake` | writing | atrion Administrator | Deletes a mandate captured by mistake, for good: only a draft without properties and documents; its company stays, archived. ([REST](../../api/referenz/mandate/mandate_delete_mistake.md)) |
| `mandate_reactivate` | writing | atrion Administrator | Takes back a termination, or brings an archived mandate back to active. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | reading | atrion User | Reads one mandate by its id with all fields the API shows. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_request_activation` | writing | atrion User | Asks the administrators responsible for its teams, otherwise every one, to check and activate a mandate in draft: a to-do for each. ([REST](../../api/referenz/mandate/mandate_request_activation.md)) |
| `mandate_search` | reading | atrion User | Searches mandates by filter, free text and sort. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | writing | atrion Administrator | Terminates an active mandate to date_end, the last day of its management. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | writing | atrion User | Changes fields of a mandate. ([REST](../../api/referenz/mandate/mandate_update.md)) |
