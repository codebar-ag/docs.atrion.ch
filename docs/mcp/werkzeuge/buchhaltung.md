---
description: "MCP-Werkzeuge von atrion für Buchhaltung: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Buchhaltung

Rechnungen, Buchungen und Zahlungen eines Mandats lesen, mit Saldi und offenen Posten. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `journal_entry_read` | lesend | account.group_account_invoice | Liest eine Rechnung oder Buchung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/buchhaltung/journal_entry_read.md)) |
| `journal_entry_search` | lesend | account.group_account_invoice | Sucht Rechnungen und Buchungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/buchhaltung/journal_entry_search.md)) |
| `accounting_balances` | lesend | account.group_account_invoice | Der Saldo jedes Kontos eines Mandats an einem Tag, mit Soll und Haben einer Periode; nur gebuchte Einträge zählen. ([REST](../../api/referenz/buchhaltung/accounting_balances.md)) |
| `accounting_open_items` | lesend | account.group_account_invoice | Was heute offen ist, je Kontakt: Forderungen oder Verbindlichkeiten eines Mandats. ([REST](../../api/referenz/buchhaltung/accounting_open_items.md)) |
| `journal_item_read` | lesend | account.group_account_invoice | Liest eine Buchungszeile über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/buchhaltung/journal_item_read.md)) |
| `journal_item_search` | lesend | account.group_account_invoice | Sucht Buchungszeilen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/buchhaltung/journal_item_search.md)) |
| `payment_read` | lesend | account.group_account_invoice | Liest eine Zahlung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/buchhaltung/payment_read.md)) |
| `payment_search` | lesend | account.group_account_invoice | Sucht Zahlungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/buchhaltung/payment_search.md)) |
