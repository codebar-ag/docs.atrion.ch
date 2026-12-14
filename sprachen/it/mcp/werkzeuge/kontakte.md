---
description: "Strumenti MCP di atrion per Contatti e indirizzi: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contatti e indirizzi

Persone e aziende con i loro ulteriori indirizzi. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `contact_archive` | scrittura | atrion Administrator | Archives a contact. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | scrittura | atrion User | Creates a contact. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_move` | scrittura | atrion User | Moves a contact to a new main address from a date on. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lettura | atrion User | Reads one contact by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lettura | atrion User | Searches contacts by filter, free text and sort. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | scrittura | atrion User | Changes fields of a contact. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `address_archive` | scrittura | atrion User | Archives a address. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | scrittura | atrion User | Creates a address. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lettura | atrion User | Reads one address by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lettura | atrion User | Searches addresses by filter, free text and sort. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | scrittura | atrion User | Changes fields of a address. ([REST](../../api/referenz/kontakte/address_update.md)) |
