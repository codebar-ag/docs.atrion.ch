---
description: "MCP-Werkzeuge von atrion für Mandate: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandate

Mandate anlegen, suchen, ändern und durch ihren Lebenslauf führen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `mandate_activate` | schreibend | atrion Administrator | Activates a mandate in draft after checking its basic data (name, address, start). ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | schreibend | atrion Administrator | Archives a mandate. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | schreibend | atrion User | Creates a mandate. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_reactivate` | schreibend | atrion Administrator | Takes back a termination, or brings an archived mandate back to active. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | lesend | atrion User | Reads one mandate by its id with all fields the API shows. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_search` | lesend | atrion User | Searches mandates by filter, free text and sort. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | schreibend | atrion Administrator | Terminates an active mandate: it stays active until date_end. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | schreibend | atrion User | Changes fields of a mandate. ([REST](../../api/referenz/mandate/mandate_update.md)) |
