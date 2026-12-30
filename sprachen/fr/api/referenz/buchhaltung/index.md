---
description: "Référence de l'API atrion : Comptabilité. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Comptabilité

Lire les factures, écritures et paiements d'un mandat, avec les soldes et les postes ouverts.

<div class="atrion-karten" markdown>
[**journal_entry_search** `GET /journal_entries` Recherche les factures et écritures par filtre, texte libre et tri.](journal_entry_search.md)
[**journal_entry_read** `GET /journal_entries/{id}` Lit une facture ou une écriture par son id, avec tous les champs que l'API affiche.](journal_entry_read.md)
[**opening_balance_reverse** `POST /journal_entries/{id}/reverse` Extourne les soldes d'ouverture d'un mandat, seule façon de les corriger, et renvoie l'extourne ; les deux écritures restent.](opening_balance_reverse.md)
[**opening_balance_create** `POST /op/opening_balance.create` Saisit les soldes d'ouverture des locataires et propriétaires d'un mandat en une seule écriture comptabilisée : chacun sur les créances 1100 avec son contact et son immeuble, les avoirs aussi, contre les bénéfices non distribués.](opening_balance_create.md)
[**journal_item_search** `GET /journal_items` Recherche les lignes d'écriture par filtre, texte libre et tri.](journal_item_search.md)
[**journal_item_read** `GET /journal_items/{id}` Lit une ligne d'écriture par son id, avec tous les champs que l'API affiche.](journal_item_read.md)
[**accounting_balances** `POST /op/accounting.balances` Le solde de chaque compte d'un mandat à une date, avec débit et crédit d'une période ; seules les écritures comptabilisées comptent.](accounting_balances.md)
[**accounting_open_items** `POST /op/accounting.open_items` Ce qui est ouvert aujourd'hui, par contact : créances ou dettes d'un mandat.](accounting_open_items.md)
[**payment_search** `GET /payments` Recherche les paiements par filtre, texte libre et tri.](payment_search.md)
[**payment_read** `GET /payments/{id}` Lit un paiement par son id, avec tous les champs que l'API affiche.](payment_read.md)
</div>
