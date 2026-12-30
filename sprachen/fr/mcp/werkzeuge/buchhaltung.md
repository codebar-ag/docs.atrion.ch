---
description: "Outils MCP d'atrion pour Comptabilité : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Comptabilité

Lire les factures, écritures et paiements d'un mandat, avec les soldes et les postes ouverts. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `journal_entry_read` | lecture | account.group_account_invoice | Lit une facture ou une écriture par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/buchhaltung/journal_entry_read.md)) |
| `journal_entry_search` | lecture | account.group_account_invoice | Recherche les factures et écritures par filtre, texte libre et tri. ([REST](../../api/referenz/buchhaltung/journal_entry_search.md)) |
| `opening_balance_create` | écriture | account.group_account_user | Saisit les soldes d'ouverture des locataires et propriétaires d'un mandat en une seule écriture comptabilisée : chacun sur les créances 1100 avec son contact et son immeuble, les avoirs aussi, contre les bénéfices non distribués. ([REST](../../api/referenz/buchhaltung/opening_balance_create.md)) |
| `opening_balance_reverse` | écriture | account.group_account_user | Extourne les soldes d'ouverture d'un mandat, seule façon de les corriger, et renvoie l'extourne ; les deux écritures restent. ([REST](../../api/referenz/buchhaltung/opening_balance_reverse.md)) |
| `accounting_balances` | lecture | account.group_account_invoice | Le solde de chaque compte d'un mandat à une date, avec débit et crédit d'une période ; seules les écritures comptabilisées comptent. ([REST](../../api/referenz/buchhaltung/accounting_balances.md)) |
| `accounting_open_items` | lecture | account.group_account_invoice | Ce qui est ouvert aujourd'hui, par contact : créances ou dettes d'un mandat. ([REST](../../api/referenz/buchhaltung/accounting_open_items.md)) |
| `journal_item_read` | lecture | account.group_account_invoice | Lit une ligne d'écriture par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/buchhaltung/journal_item_read.md)) |
| `journal_item_search` | lecture | account.group_account_invoice | Recherche les lignes d'écriture par filtre, texte libre et tri. ([REST](../../api/referenz/buchhaltung/journal_item_search.md)) |
| `payment_read` | lecture | account.group_account_invoice | Lit un paiement par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/buchhaltung/payment_read.md)) |
| `payment_search` | lecture | account.group_account_invoice | Recherche les paiements par filtre, texte libre et tri. ([REST](../../api/referenz/buchhaltung/payment_search.md)) |
