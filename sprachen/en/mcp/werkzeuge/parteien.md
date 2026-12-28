---
description: "atrion MCP tools for Parties and memberships: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parties and memberships

Parties (person, company, community) and their members with role and share. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `party_archive` | writing | atrion User | Archives a party. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | writing | atrion User | Creates a party. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_delete_mistake` | writing | atrion Administrator | Deletes a party captured by mistake, for good: only while no mandate, lease, deposit or property refers to it, with its memberships and the address of a community. ([REST](../../api/referenz/parteien/party_delete_mistake.md)) |
| `party_find_duplicates` | reading | atrion User | Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | writing | atrion User | Moves a party to a new address from a date on. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | reading | atrion User | Reads one party by its id with all fields the API shows. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | reading | atrion User | Searches parties by filter, free text and sort. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | writing | atrion User | Changes fields of a party. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | writing | atrion User | Corrects dates, share or role of a membership afterwards, with a required note. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | writing | atrion User | Creates a membership. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | writing | atrion User | Ends a membership on a date with a reason, optionally with a successor. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | reading | atrion User | Reads one membership by its id with all fields the API shows. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | reading | atrion User | Searches memberships by filter, free text and sort. ([REST](../../api/referenz/parteien/membership_search.md)) |
