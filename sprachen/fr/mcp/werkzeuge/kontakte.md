---
description: "Outils MCP d'atrion pour Contacts et adresses : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contacts et adresses

Personnes et entreprises avec leurs autres adresses. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `contact_archive` | écriture | atrion Administrator | Archives a contact. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | écriture | atrion User | Creates a contact. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_move` | écriture | atrion User | Moves a contact to a new main address from a date on. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lecture | atrion User | Reads one contact by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lecture | atrion User | Searches contacts by filter, free text and sort. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | écriture | atrion User | Changes fields of a contact. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `address_archive` | écriture | atrion User | Archives a address. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | écriture | atrion User | Creates a address. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lecture | atrion User | Reads one address by its id with all fields the API shows. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lecture | atrion User | Searches addresses by filter, free text and sort. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | écriture | atrion User | Changes fields of a address. ([REST](../../api/referenz/kontakte/address_update.md)) |
