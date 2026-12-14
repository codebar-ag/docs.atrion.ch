---
description: "MCP-Werkzeuge von atrion für Parteien und Mitgliedschaften: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parteien und Mitgliedschaften

Parteien (Person, Firma, Gemeinschaft) und ihre Mitglieder mit Rolle und Anteil. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `party_archive` | schreibend | atrion Administrator | Archives a party. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | schreibend | atrion User | Creates a party. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_find_duplicates` | lesend | atrion User | Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | schreibend | atrion User | Moves a party to a new address from a date on. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | lesend | atrion User | Reads one party by its id with all fields the API shows. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | lesend | atrion User | Searches parties by filter, free text and sort. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | schreibend | atrion User | Changes fields of a party. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | schreibend | atrion Administrator | Corrects dates, share or role of a membership afterwards, with a required note. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | schreibend | atrion User | Creates a membership. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | schreibend | atrion User | Ends a membership on a date with a reason. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | lesend | atrion User | Reads one membership by its id with all fields the API shows. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | lesend | atrion User | Searches memberships by filter, free text and sort. ([REST](../../api/referenz/parteien/membership_search.md)) |
