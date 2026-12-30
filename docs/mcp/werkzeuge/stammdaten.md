---
description: "MCP-Werkzeuge von atrion für Stammdaten: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Stammdaten

Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `bank_read` | lesend | atrion User | Liest eine Bank des Bankenstamms über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | lesend | atrion User | Sucht Banken des Bankenstamms nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `document_type_read` | lesend | atrion User | Liest eine Dokumentart über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | lesend | atrion User | Sucht Dokumentarten nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `house_knowledge_archive` | schreibend | atrion Administrator | Archiviert einen Text des Hauswissens. ([REST](../../api/referenz/stammdaten/house_knowledge_archive.md)) |
| `house_knowledge_create` | schreibend | atrion Administrator | Legt einen Text des Hauswissens an. ([REST](../../api/referenz/stammdaten/house_knowledge_create.md)) |
| `house_knowledge_delete_mistake` | schreibend | atrion Administrator | Löscht einen irrtümlich erfassten Text des Hauswissens endgültig: Nichts verweist auf ihn; frühere Antworten behalten ihr kurzes Zitat. ([REST](../../api/referenz/stammdaten/house_knowledge_delete_mistake.md)) |
| `house_knowledge_read` | lesend | atrion Administrator | Liest einen Text des Hauswissens über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/house_knowledge_read.md)) |
| `house_knowledge_search` | lesend | atrion Administrator | Sucht Texte des Hauswissens nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/house_knowledge_search.md)) |
| `house_knowledge_update` | schreibend | atrion Administrator | Ändert Felder des Textes des Hauswissens. ([REST](../../api/referenz/stammdaten/house_knowledge_update.md)) |
| `inbox_configure` | schreibend | base.group_system | Ändert die E-Mail-Adresse des Eingangs und wessen E-Mails er annimmt. ([REST](../../api/referenz/stammdaten/inbox_configure.md)) |
| `inbox_settings` | lesend | base.group_system | Zeigt die E-Mail-Adresse des Eingangs und wessen E-Mails er annimmt. ([REST](../../api/referenz/stammdaten/inbox_settings.md)) |
| `mandate_bank_account_confirm` | schreibend | account.group_validate_bank_account | Bestätigt ein Konto eines Mandats als echt, damit Odoo Rechnungen damit bucht: Vergleiche die IBAN zuerst mit einem Dokument der Bank und gib die verglichene mit. ([REST](../../api/referenz/stammdaten/mandate_bank_account_confirm.md)) |
| `mandate_bank_account_read` | lesend | atrion User | Liest ein Bankkonto eines Mandats über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/mandate_bank_account_read.md)) |
| `mandate_bank_account_search` | lesend | atrion User | Sucht Bankkonten der Mandate nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/mandate_bank_account_search.md)) |
| `address_check` | lesend | atrion User | Prüft Adressen gegen das Strassenverzeichnis der Post: PLZ, Strasse und Hausnummer, tolerant gegenüber Abkürzungen (Str., St.), Akzenten und kleinen Tippfehlern, mit der Schreibweise der Post. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | lesend | atrion User | Findet die Bank einer Schweizer oder Liechtensteiner IBAN im Bankenstamm von SIX: den Eintrag ihrer IID, die Bank, deren Angaben gelten (die Nachfolgerin einer fusionierten Bank, die Inhaberin einer QR-IID), und einen Hinweis für QR-IBAN sowie fusionierte, ungültige und unbekannte Banken. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lesend | atrion User | Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, Bezeichnungen auf Deutsch, Französisch, Italienisch und Englisch, Position und Aktiv-Kennzeichen. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | lesend | atrion User | Die zwei Zahlen, auf denen ein Mietzins in der Schweiz beruht, für einen Tag: der gültige Referenzzinssatz und der letzte publizierte Landesindex der Konsumentenpreise. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | lesend | atrion User | Die Angaben eines ZEFIX-Eintrags nach seiner UID, mit der Rechtsdomiziladresse und bei einer übernommenen Firma ihren Nachfolgerinnen. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lesend | atrion User | Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | schreibend | atrion Administrator | Archiviert eine Branche oder einen Beruf. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | schreibend | atrion Administrator | Legt eine Branche oder einen Beruf an. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lesend | atrion User | Liest eine Branche oder einen Beruf über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lesend | atrion User | Sucht Branchen und Berufe nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | schreibend | atrion Administrator | Ändert Felder der Branche oder des Berufs. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `master_team_role_archive` | schreibend | atrion Administrator | Archiviert eine Rolle im Team. ([REST](../../api/referenz/stammdaten/master_team_role_archive.md)) |
| `master_team_role_create` | schreibend | atrion Administrator | Legt eine Rolle im Team an. ([REST](../../api/referenz/stammdaten/master_team_role_create.md)) |
| `master_team_role_read` | lesend | atrion User | Liest eine Rolle im Team über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/master_team_role_read.md)) |
| `master_team_role_search` | lesend | atrion User | Sucht Rollen im Team nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/master_team_role_search.md)) |
| `master_team_role_update` | schreibend | atrion Administrator | Ändert Felder einer Rolle im Team. ([REST](../../api/referenz/stammdaten/master_team_role_update.md)) |
| `municipality_read` | lesend | atrion User | Liest eine Gemeinde über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lesend | atrion User | Sucht Gemeinden nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `postal_code_read` | lesend | atrion User | Liest eine Postleitzahl über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lesend | atrion User | Sucht Postleitzahlen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `street_read` | lesend | atrion User | Liest eine Strasse der Post über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | lesend | atrion User | Sucht Strassen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/street_search.md)) |
