---
description: "atrion MCP tools for Inbox: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Inbox

Put documents into the inbox, check, file and take them back, and the rules per document type. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `inbox_entry_archive` | writing | atrion_inbox.group_inbox | Archives an inbox entry. ([REST](../../api/referenz/eingang/inbox_entry_archive.md)) |
| `inbox_entry_create` | writing | atrion_inbox.group_inbox | Creates an inbox entry. ([REST](../../api/referenz/eingang/inbox_entry_create.md)) |
| `inbox_entry_file` | writing | atrion_inbox.group_inbox | Files a document of the inbox at its records, with a reference. ([REST](../../api/referenz/eingang/inbox_entry_file.md)) |
| `inbox_entry_read` | reading | atrion_inbox.group_inbox | Reads one inbox entry by its id with all fields the API shows. ([REST](../../api/referenz/eingang/inbox_entry_read.md)) |
| `inbox_entry_retry` | writing | atrion_inbox.group_inbox | Reads and recognises a document of the inbox once more in the background, more thoroughly than the first time: after an error or when its text or data are wrong. ([REST](../../api/referenz/eingang/inbox_entry_retry.md)) |
| `inbox_entry_search` | reading | atrion_inbox.group_inbox | Searches inbox entries by filter, free text and sort. ([REST](../../api/referenz/eingang/inbox_entry_search.md)) |
| `inbox_entry_take_back` | writing | atrion_inbox.group_inbox | Takes a filed document back into the inbox, for example when it was filed at the wrong mandate: no record shows it any more, its reference stays. ([REST](../../api/referenz/eingang/inbox_entry_take_back.md)) |
| `inbox_entry_text` | reading | atrion_inbox.group_inbox | Reads the text of a document of the inbox in parts of 8000 characters, and the e-mail it came with. ([REST](../../api/referenz/eingang/inbox_entry_text.md)) |
| `inbox_entry_update` | writing | atrion_inbox.group_inbox | Changes fields of an inbox entry. ([REST](../../api/referenz/eingang/inbox_entry_update.md)) |
| `inbox_rule_read` | reading | atrion_inbox.group_inbox | Reads one inbox rule by its id with all fields the API shows. ([REST](../../api/referenz/eingang/inbox_rule_read.md)) |
| `inbox_rule_search` | reading | atrion_inbox.group_inbox | Searches inbox rules by filter, free text and sort. ([REST](../../api/referenz/eingang/inbox_rule_search.md)) |
| `inbox_rule_update` | writing | atrion Administrator | Changes fields of an inbox rule. ([REST](../../api/referenz/eingang/inbox_rule_update.md)) |
