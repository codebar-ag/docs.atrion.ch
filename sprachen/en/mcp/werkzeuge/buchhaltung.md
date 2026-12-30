---
description: "atrion MCP tools for Accounting: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Accounting

Read the invoices, journal entries and payments of a mandate, with balances and open items. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `journal_entry_read` | reading | account.group_account_invoice | Reads one invoice or journal entry by its id with all fields the API shows. ([REST](../../api/referenz/buchhaltung/journal_entry_read.md)) |
| `journal_entry_search` | reading | account.group_account_invoice | Searches journal entries by filter, free text and sort. ([REST](../../api/referenz/buchhaltung/journal_entry_search.md)) |
| `opening_balance_create` | writing | account.group_account_user | Enters the opening balances of the tenants and owners of a mandate as one posted entry: each on the receivables 1100 with its contact and property, credits too, against the undistributed profits. ([REST](../../api/referenz/buchhaltung/opening_balance_create.md)) |
| `opening_balance_reverse` | writing | account.group_account_user | Reverses the opening balances of a mandate, the only way to correct them, and returns the reversal; both entries stay. ([REST](../../api/referenz/buchhaltung/opening_balance_reverse.md)) |
| `accounting_balances` | reading | account.group_account_invoice | The balance of every account of a mandate on a day, with debit and credit of a period; only posted entries count. ([REST](../../api/referenz/buchhaltung/accounting_balances.md)) |
| `accounting_open_items` | reading | account.group_account_invoice | What is open today, by partner: receivables or payables of a mandate. ([REST](../../api/referenz/buchhaltung/accounting_open_items.md)) |
| `journal_item_read` | reading | account.group_account_invoice | Reads one journal item by its id with all fields the API shows. ([REST](../../api/referenz/buchhaltung/journal_item_read.md)) |
| `journal_item_search` | reading | account.group_account_invoice | Searches journal items by filter, free text and sort. ([REST](../../api/referenz/buchhaltung/journal_item_search.md)) |
| `payment_read` | reading | account.group_account_invoice | Reads one payment by its id with all fields the API shows. ([REST](../../api/referenz/buchhaltung/payment_read.md)) |
| `payment_search` | reading | account.group_account_invoice | Searches payments by filter, free text and sort. ([REST](../../api/referenz/buchhaltung/payment_search.md)) |
