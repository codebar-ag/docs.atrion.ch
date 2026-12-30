---
description: "Riferimento dell'API di atrion: Contabilità. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contabilità

Leggere fatture, registrazioni e pagamenti di un mandato, con saldi e partite aperte.

<div class="atrion-karten" markdown>
[**journal_entry_search** `GET /journal_entries` Cerca fatture e registrazioni per filtro, testo libero e ordinamento.](journal_entry_search.md)
[**journal_entry_read** `GET /journal_entries/{id}` Legge una fattura o una registrazione tramite il suo id, con tutti i campi mostrati dall'API.](journal_entry_read.md)
[**opening_balance_reverse** `POST /journal_entries/{id}/reverse` Storna i saldi di apertura di un mandato, l'unico modo per correggerli, e restituisce lo storno; entrambe le registrazioni restano.](opening_balance_reverse.md)
[**opening_balance_create** `POST /op/opening_balance.create` Registra i saldi di apertura dei conduttori e proprietari di un mandato in un'unica registrazione contabilizzata: ciascuno sui crediti 1100 con contatto e immobile, anche gli averi, contro gli utili non distribuiti.](opening_balance_create.md)
[**journal_item_search** `GET /journal_items` Cerca le righe di registrazione per filtro, testo libero e ordinamento.](journal_item_search.md)
[**journal_item_read** `GET /journal_items/{id}` Legge una riga di registrazione tramite il suo id, con tutti i campi mostrati dall'API.](journal_item_read.md)
[**accounting_balances** `POST /op/accounting.balances` Il saldo di ogni conto di un mandato a una data, con dare e avere di un periodo; contano solo le registrazioni confermate.](accounting_balances.md)
[**accounting_open_items** `POST /op/accounting.open_items` Ciò che è aperto oggi, per contatto: crediti o debiti di un mandato.](accounting_open_items.md)
[**payment_search** `GET /payments` Cerca i pagamenti per filtro, testo libero e ordinamento.](payment_search.md)
[**payment_read** `GET /payments/{id}` Legge un pagamento tramite il suo id, con tutti i campi mostrati dall'API.](payment_read.md)
</div>
