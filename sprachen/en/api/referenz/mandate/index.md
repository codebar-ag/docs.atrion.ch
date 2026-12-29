---
description: "atrion API reference: Mandates. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandates

Create, search and change mandates and take them through their life cycle.

<div class="atrion-karten" markdown>
[**mandate_search** `GET /mandates` Searches mandates by filter, free text and sort.](mandate_search.md)
[**mandate_create** `POST /mandates` Creates a mandate.](mandate_create.md)
[**mandate_read** `GET /mandates/{id}` Reads one mandate by its id with all fields the API shows.](mandate_read.md)
[**mandate_update** `PATCH /mandates/{id}` Changes fields of a mandate.](mandate_update.md)
[**mandate_activate** `POST /mandates/{id}/activate` Activates a mandate in draft after checking its basic data (name, address, start).](mandate_activate.md)
[**mandate_archive** `POST /mandates/{id}/archive` Archives a mandate.](mandate_archive.md)
[**mandate_delete_mistake** `POST /mandates/{id}/delete_mistake` Deletes a mandate captured by mistake, for good: only a draft without properties and documents; its company stays, archived.](mandate_delete_mistake.md)
[**mandate_reactivate** `POST /mandates/{id}/reactivate` Takes back a termination, or brings an archived mandate back to active.](mandate_reactivate.md)
[**mandate_request_activation** `POST /mandates/{id}/request_activation` Asks the administrators responsible for its teams, otherwise every one, to check and activate a mandate in draft: a to-do for each.](mandate_request_activation.md)
[**mandate_terminate** `POST /mandates/{id}/terminate` Terminates an active mandate to date_end, the last day of its management.](mandate_terminate.md)
</div>
