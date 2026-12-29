---
description: "atrion API reference: Parties and memberships. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parties and memberships

Parties (person, company, community) and their members with role and share.

<div class="atrion-karten" markdown>
[**party_find_duplicates** `POST /op/party.find_duplicates` Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members.](party_find_duplicates.md)
[**party_search** `GET /parties` Searches parties by filter, free text and sort.](party_search.md)
[**party_create** `POST /parties` Creates a party.](party_create.md)
[**party_read** `GET /parties/{id}` Reads one party by its id with all fields the API shows.](party_read.md)
[**party_update** `PATCH /parties/{id}` Changes fields of a party.](party_update.md)
[**party_archive** `POST /parties/{id}/archive` Archives a party.](party_archive.md)
[**party_delete_mistake** `POST /parties/{id}/delete_mistake` Deletes a party captured by mistake, for good: only while no mandate, lease, deposit or property refers to it, with its memberships and the address of a community.](party_delete_mistake.md)
[**party_move** `POST /parties/{id}/move` Moves a party to a new address from a date on.](party_move.md)
[**membership_search** `GET /memberships` Searches memberships by filter, free text and sort.](membership_search.md)
[**membership_create** `POST /memberships` Creates a membership.](membership_create.md)
[**membership_read** `GET /memberships/{id}` Reads one membership by its id with all fields the API shows.](membership_read.md)
[**membership_correct** `POST /memberships/{id}/correct` Corrects dates, share or role of a membership afterwards, with a required note.](membership_correct.md)
[**membership_end** `POST /memberships/{id}/end` Ends a membership on a date with a reason, optionally with a successor.](membership_end.md)
</div>
