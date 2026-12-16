---
description: "atrion MCP tools for Contacts and addresses: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contacts and addresses

People and companies with their further addresses. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `contact_archive` | writing | atrion Administrator | Archives a contact. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | writing | atrion User | Creates a contact. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_merge` | writing | atrion Administrator | Merges duplicates into one contact with Odoo's merge: memberships, addresses, communications, bank accounts, mandates and history move to the contact that stays, the duplicates are deleted. ([REST](../../api/referenz/kontakte/contact_merge.md)) |
| `contact_move` | writing | atrion User | Moves a contact to a new main address from a date on. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | reading | atrion User | Reads one contact by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | reading | atrion User | Searches contacts by filter, free text and sort. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | writing | atrion User | Changes fields of a contact. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `contact_update_from_zefix` | writing | atrion User | Updates a company from ZEFIX, the central business name index of the Swiss commercial registers: by its UID, else by its name when exactly one entry carries exactly that name. ([REST](../../api/referenz/kontakte/contact_update_from_zefix.md)) |
| `address_archive` | writing | atrion User | Archives a address. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | writing | atrion User | Creates a address. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | reading | atrion User | Reads one address by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | reading | atrion User | Searches addresses by filter, free text and sort. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | writing | atrion User | Changes fields of a address. ([REST](../../api/referenz/kontakte/address_update.md)) |
