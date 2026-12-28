---
description: "atrion API reference: Inbox. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Inbox

Put documents into the inbox, check, file and take them back, and the rules per document type.

<div class="atrion-karten" markdown>
[**inbox_entry_search** `GET /inbox_entries` Searches inbox entries by filter, free text and sort.](inbox_entry_search.md)
[**inbox_entry_create** `POST /inbox_entries` Creates an inbox entry.](inbox_entry_create.md)
[**inbox_entry_read** `GET /inbox_entries/{id}` Reads one inbox entry by its id with all fields the API shows.](inbox_entry_read.md)
[**inbox_entry_update** `PATCH /inbox_entries/{id}` Changes fields of an inbox entry.](inbox_entry_update.md)
[**inbox_entry_archive** `POST /inbox_entries/{id}/archive` Archives an inbox entry.](inbox_entry_archive.md)
[**inbox_entry_file** `POST /inbox_entries/{id}/file` Files a document of the inbox at its records, with a reference.](inbox_entry_file.md)
[**inbox_entry_retry** `POST /inbox_entries/{id}/retry` Reads and recognises a document of the inbox once more in the background, more thoroughly than the first time: after an error or when its text or data are wrong.](inbox_entry_retry.md)
[**inbox_entry_take_back** `POST /inbox_entries/{id}/take_back` Takes a filed document back into the inbox, for example when it was filed at the wrong mandate: no record shows it any more, its reference stays.](inbox_entry_take_back.md)
[**inbox_entry_text** `POST /inbox_entries/{id}/text` Reads the text of a document of the inbox in parts of 8000 characters, and the e-mail it came with.](inbox_entry_text.md)
[**inbox_rule_search** `GET /inbox_rules` Searches inbox rules by filter, free text and sort.](inbox_rule_search.md)
[**inbox_rule_read** `GET /inbox_rules/{id}` Reads one inbox rule by its id with all fields the API shows.](inbox_rule_read.md)
[**inbox_rule_update** `PATCH /inbox_rules/{id}` Changes fields of an inbox rule.](inbox_rule_update.md)
</div>
