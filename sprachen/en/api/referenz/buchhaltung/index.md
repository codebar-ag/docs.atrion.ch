---
description: "atrion API reference: Accounting. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Accounting

Read the invoices, journal entries and payments of a mandate, with balances and open items.

<div class="atrion-karten" markdown>
[**journal_entry_search** `GET /journal_entries` Searches journal entries by filter, free text and sort.](journal_entry_search.md)
[**journal_entry_read** `GET /journal_entries/{id}` Reads one invoice or journal entry by its id with all fields the API shows.](journal_entry_read.md)
[**opening_balance_reverse** `POST /journal_entries/{id}/reverse` Reverses the opening balances of a mandate, the only way to correct them, and returns the reversal; both entries stay.](opening_balance_reverse.md)
[**opening_balance_create** `POST /op/opening_balance.create` Enters the opening balances of the tenants and owners of a mandate as one posted entry: each on the receivables 1100 with its contact and property, credits too, against the undistributed profits.](opening_balance_create.md)
[**journal_item_search** `GET /journal_items` Searches journal items by filter, free text and sort.](journal_item_search.md)
[**journal_item_read** `GET /journal_items/{id}` Reads one journal item by its id with all fields the API shows.](journal_item_read.md)
[**accounting_balances** `POST /op/accounting.balances` The balance of every account of a mandate on a day, with debit and credit of a period; only posted entries count.](accounting_balances.md)
[**accounting_open_items** `POST /op/accounting.open_items` What is open today, by partner: receivables or payables of a mandate.](accounting_open_items.md)
[**payment_search** `GET /payments` Searches payments by filter, free text and sort.](payment_search.md)
[**payment_read** `GET /payments/{id}` Reads one payment by its id with all fields the API shows.](payment_read.md)
</div>
