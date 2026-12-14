---
description: "Strumenti MCP di atrion per Mandati: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandati

Creare, cercare e modificare mandati e accompagnarli lungo il loro ciclo di vita. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `mandate_activate` | scrittura | atrion Administrator | Activates a mandate in draft after checking its basic data (name, address, start). ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | scrittura | atrion Administrator | Archives a mandate. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | scrittura | atrion User | Creates a mandate. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_reactivate` | scrittura | atrion Administrator | Takes back a termination, or brings an archived mandate back to active. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | lettura | atrion User | Reads one mandate by its id with all fields the API shows. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_search` | lettura | atrion User | Searches mandates by filter, free text and sort. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | scrittura | atrion Administrator | Terminates an active mandate: it stays active until date_end. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | scrittura | atrion User | Changes fields of a mandate. ([REST](../../api/referenz/mandate/mandate_update.md)) |
