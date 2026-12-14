---
description: "Strumenti MCP di atrion per Parti e appartenenze: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parti e appartenenze

Parti (persona, azienda, comunione) e i loro membri con ruolo e quota. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `party_archive` | scrittura | atrion Administrator | Archives a party. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | scrittura | atrion User | Creates a party. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_find_duplicates` | lettura | atrion User | Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | scrittura | atrion User | Moves a party to a new address from a date on. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | lettura | atrion User | Reads one party by its id with all fields the API shows. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | lettura | atrion User | Searches parties by filter, free text and sort. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | scrittura | atrion User | Changes fields of a party. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | scrittura | atrion Administrator | Corrects dates, share or role of a membership afterwards, with a required note. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | scrittura | atrion User | Creates a membership. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | scrittura | atrion User | Ends a membership on a date with a reason. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | lettura | atrion User | Reads one membership by its id with all fields the API shows. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | lettura | atrion User | Searches memberships by filter, free text and sort. ([REST](../../api/referenz/parteien/membership_search.md)) |
