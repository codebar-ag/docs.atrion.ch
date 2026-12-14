---
description: "Référence de l'API atrion : Mandats. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandats

Créer, rechercher et modifier des mandats et les conduire tout au long de leur cycle de vie.

<div class="atrion-karten" markdown>
[**mandate_search** `GET /mandates` Searches mandates by filter, free text and sort.](mandate_search.md)
[**mandate_create** `POST /mandates` Creates a mandate.](mandate_create.md)
[**mandate_read** `GET /mandates/{id}` Reads one mandate by its id with all fields the API shows.](mandate_read.md)
[**mandate_update** `PATCH /mandates/{id}` Changes fields of a mandate.](mandate_update.md)
[**mandate_activate** `POST /mandates/{id}/activate` Activates a mandate in draft after checking its basic data (name, address, start).](mandate_activate.md)
[**mandate_archive** `POST /mandates/{id}/archive` Archives a mandate.](mandate_archive.md)
[**mandate_reactivate** `POST /mandates/{id}/reactivate` Takes back a termination, or brings an archived mandate back to active.](mandate_reactivate.md)
[**mandate_terminate** `POST /mandates/{id}/terminate` Terminates an active mandate: it stays active until date_end.](mandate_terminate.md)
</div>
