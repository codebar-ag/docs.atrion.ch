---
description: "atrion API reference: Contacts, addresses and relations. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contacts, addresses and relations

People and companies with their further addresses and the relations between them, for example a deputyship.

<div class="atrion-karten" markdown>
[**contact_search** `GET /contacts` Searches contacts by filter, free text and sort.](contact_search.md)
[**contact_create** `POST /contacts` Creates a contact.](contact_create.md)
[**contact_read** `GET /contacts/{id}` Reads one contact by its id with all fields the API shows.](contact_read.md)
[**contact_update** `PATCH /contacts/{id}` Changes fields of a contact.](contact_update.md)
[**contact_anonymise** `POST /contacts/{id}/anonymise` Erases the personal data of a contact for good (art.](contact_anonymise.md)
[**contact_anonymise_preview** `POST /contacts/{id}/anonymise_preview` Shows what anonymising a contact would empty, what stays and why, and every reason that keeps it from being anonymised (running lease, retention of a mandate).](contact_anonymise_preview.md)
[**contact_archive** `POST /contacts/{id}/archive` Archives a contact.](contact_archive.md)
[**contact_data_report** `POST /contacts/{id}/data_report` Creates the complete information about a person under art.](contact_data_report.md)
[**contact_merge** `POST /contacts/{id}/merge` Merges duplicates into one contact with Odoo's merge: memberships, addresses, communications, bank accounts, mandates and history move to the contact that stays, the duplicates are deleted.](contact_merge.md)
[**contact_move** `POST /contacts/{id}/move` Moves a contact to a new main address from a date on.](contact_move.md)
[**contact_set_dispute_note** `POST /contacts/{id}/set_dispute_note` Sets, changes or removes the dispute note of a contact (art.](contact_set_dispute_note.md)
[**contact_update_from_zefix** `POST /contacts/{id}/update_from_zefix` Updates a company from ZEFIX, the central business name index of the Swiss commercial registers: by its UID, else by its name when exactly one entry carries exactly that name.](contact_update_from_zefix.md)
[**contact_address_list** `POST /op/contact.address_list` Lists tenants, owners and members with the recipient block of a letter (Swiss Post), as PDF or CSV, for the mandates the user sees.](contact_address_list.md)
[**contact_birthday_list** `POST /op/contact.birthday_list` Lists the birthdays of tenants, owners and members in a period, as PDF or CSV, for the mandates the user sees.](contact_birthday_list.md)
[**address_search** `GET /addresses` Searches addresses by filter, free text and sort.](address_search.md)
[**address_create** `POST /addresses` Creates an address.](address_create.md)
[**address_read** `GET /addresses/{id}` Reads one address by its id with all fields the API shows.](address_read.md)
[**address_update** `PATCH /addresses/{id}` Changes fields of an address.](address_update.md)
[**address_archive** `POST /addresses/{id}/archive` Archives an address.](address_archive.md)
[**relation_search** `GET /relations` Searches relations by filter, free text and sort.](relation_search.md)
[**relation_create** `POST /relations` Creates a relation.](relation_create.md)
[**relation_read** `GET /relations/{id}` Reads one relation by its id with all fields the API shows.](relation_read.md)
[**relation_update** `PATCH /relations/{id}` Changes fields of a relation.](relation_update.md)
[**relation_correct** `POST /relations/{id}/correct` Corrects kind or dates of a relation afterwards, with a required note.](relation_correct.md)
[**relation_end** `POST /relations/{id}/end` Ends a relation on a date with a reason.](relation_end.md)
[**communication_normalize** `POST /op/communication.normalize` Formats and checks phone numbers and email addresses exactly like atrion does when a contact saves them: numbers in E.164 by the country, email addresses in lower case.](communication_normalize.md)
</div>
