---
description: "Outils MCP d'atrion pour Mandats : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandats

Créer, rechercher et modifier des mandats et les conduire tout au long de leur cycle de vie. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `mandate_activate` | écriture | atrion Administrator | Activates a mandate in draft after checking its basic data (name, address, start). ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | écriture | atrion Administrator | Archives a mandate. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | écriture | atrion User | Creates a mandate. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_reactivate` | écriture | atrion Administrator | Takes back a termination, or brings an archived mandate back to active. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | lecture | atrion User | Reads one mandate by its id with all fields the API shows. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_search` | lecture | atrion User | Searches mandates by filter, free text and sort. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | écriture | atrion Administrator | Terminates an active mandate: it stays active until date_end. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | écriture | atrion User | Changes fields of a mandate. ([REST](../../api/referenz/mandate/mandate_update.md)) |
