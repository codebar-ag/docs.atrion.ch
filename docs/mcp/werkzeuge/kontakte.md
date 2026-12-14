---
description: "MCP-Werkzeuge von atrion für Kontakte und Adressen: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kontakte und Adressen

Personen und Firmen mit ihren weiteren Adressen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `contact_archive` | schreibend | atrion Administrator | Archives a contact. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | schreibend | atrion User | Creates a contact. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_move` | schreibend | atrion User | Moves a contact to a new main address from a date on. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lesend | atrion User | Reads one contact by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lesend | atrion User | Searches contacts by filter, free text and sort. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | schreibend | atrion User | Changes fields of a contact. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `address_archive` | schreibend | atrion User | Archives a address. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | schreibend | atrion User | Creates a address. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lesend | atrion User | Reads one address by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lesend | atrion User | Searches addresses by filter, free text and sort. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | schreibend | atrion User | Changes fields of a address. ([REST](../../api/referenz/kontakte/address_update.md)) |
