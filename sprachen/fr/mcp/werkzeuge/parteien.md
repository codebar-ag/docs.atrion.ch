---
description: "Outils MCP d'atrion pour Parties et affiliations : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parties et affiliations

Parties (personne, entreprise, communauté) et leurs membres avec rôle et part. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `party_archive` | écriture | atrion Administrator | Archives a party. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | écriture | atrion User | Creates a party. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_find_duplicates` | lecture | atrion User | Finds possible duplicates before creating: contacts by normalised name with postcode, date of birth or UID, and communities with the same members. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | écriture | atrion User | Moves a party to a new address from a date on. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | lecture | atrion User | Reads one party by its id with all fields the API shows. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | lecture | atrion User | Searches parties by filter, free text and sort. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | écriture | atrion User | Changes fields of a party. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | écriture | atrion Administrator | Corrects dates, share or role of a membership afterwards, with a required note. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | écriture | atrion User | Creates a membership. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | écriture | atrion User | Ends a membership on a date with a reason. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | lecture | atrion User | Reads one membership by its id with all fields the API shows. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | lecture | atrion User | Searches memberships by filter, free text and sort. ([REST](../../api/referenz/parteien/membership_search.md)) |
