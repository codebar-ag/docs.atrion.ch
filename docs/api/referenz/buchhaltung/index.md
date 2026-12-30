---
description: "atrion API-Referenz: Buchhaltung. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Buchhaltung

Rechnungen, Buchungen und Zahlungen eines Mandats lesen, mit Saldi und offenen Posten.

<div class="atrion-karten" markdown>
[**journal_entry_search** `GET /journal_entries` Sucht Rechnungen und Buchungen nach Filter, Freitext und Sortierung.](journal_entry_search.md)
[**journal_entry_read** `GET /journal_entries/{id}` Liest eine Rechnung oder Buchung über die Id, mit allen Feldern, die die API zeigt.](journal_entry_read.md)
[**opening_balance_reverse** `POST /journal_entries/{id}/reverse` Storniert die Eröffnungssaldi eines Mandats, der einzige Weg, sie zu korrigieren, und gibt die Stornierung zurück; beide Buchungen bleiben.](opening_balance_reverse.md)
[**opening_balance_create** `POST /op/opening_balance.create` Erfasst die Eröffnungssaldi der Mietparteien und Eigentümer eines Mandats als eine verbuchte Buchung: jeden auf den Forderungen 1100 mit Kontakt und Liegenschaft, auch Guthaben, gegen die nicht verteilten Gewinne.](opening_balance_create.md)
[**journal_item_search** `GET /journal_items` Sucht Buchungszeilen nach Filter, Freitext und Sortierung.](journal_item_search.md)
[**journal_item_read** `GET /journal_items/{id}` Liest eine Buchungszeile über die Id, mit allen Feldern, die die API zeigt.](journal_item_read.md)
[**accounting_balances** `POST /op/accounting.balances` Der Saldo jedes Kontos eines Mandats an einem Tag, mit Soll und Haben einer Periode; nur gebuchte Einträge zählen.](accounting_balances.md)
[**accounting_open_items** `POST /op/accounting.open_items` Was heute offen ist, je Kontakt: Forderungen oder Verbindlichkeiten eines Mandats.](accounting_open_items.md)
[**payment_search** `GET /payments` Sucht Zahlungen nach Filter, Freitext und Sortierung.](payment_search.md)
[**payment_read** `GET /payments/{id}` Liest eine Zahlung über die Id, mit allen Feldern, die die API zeigt.](payment_read.md)
</div>
