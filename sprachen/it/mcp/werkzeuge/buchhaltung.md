---
description: "Strumenti MCP di atrion per Contabilità: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contabilità

Leggere fatture, registrazioni e pagamenti di un mandato, con saldi e partite aperte. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `journal_entry_read` | lettura | account.group_account_invoice | Legge una fattura o una registrazione tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/buchhaltung/journal_entry_read.md)) |
| `journal_entry_search` | lettura | account.group_account_invoice | Cerca fatture e registrazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/buchhaltung/journal_entry_search.md)) |
| `opening_balance_create` | scrittura | account.group_account_user | Registra i saldi di apertura dei conduttori e proprietari di un mandato in un'unica registrazione contabilizzata: ciascuno sui crediti 1100 con contatto e immobile, anche gli averi, contro gli utili non distribuiti. ([REST](../../api/referenz/buchhaltung/opening_balance_create.md)) |
| `opening_balance_reverse` | scrittura | account.group_account_user | Storna i saldi di apertura di un mandato, l'unico modo per correggerli, e restituisce lo storno; entrambe le registrazioni restano. ([REST](../../api/referenz/buchhaltung/opening_balance_reverse.md)) |
| `accounting_balances` | lettura | account.group_account_invoice | Il saldo di ogni conto di un mandato a una data, con dare e avere di un periodo; contano solo le registrazioni confermate. ([REST](../../api/referenz/buchhaltung/accounting_balances.md)) |
| `accounting_open_items` | lettura | account.group_account_invoice | Ciò che è aperto oggi, per contatto: crediti o debiti di un mandato. ([REST](../../api/referenz/buchhaltung/accounting_open_items.md)) |
| `journal_item_read` | lettura | account.group_account_invoice | Legge una riga di registrazione tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/buchhaltung/journal_item_read.md)) |
| `journal_item_search` | lettura | account.group_account_invoice | Cerca le righe di registrazione per filtro, testo libero e ordinamento. ([REST](../../api/referenz/buchhaltung/journal_item_search.md)) |
| `payment_read` | lettura | account.group_account_invoice | Legge un pagamento tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/buchhaltung/payment_read.md)) |
| `payment_search` | lettura | account.group_account_invoice | Cerca i pagamenti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/buchhaltung/payment_search.md)) |
