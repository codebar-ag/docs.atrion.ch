---
description: "MCP-Werkzeuge von atrion für Kontakte, Adressen und Beziehungen: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kontakte, Adressen und Beziehungen

Personen und Firmen mit ihren weiteren Adressen und den Beziehungen zwischen ihnen, zum Beispiel einer Beistandschaft. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `contact_address_list` | lesend | atrion User | Listet Mietparteien, Eigentümerschaften und Mitglieder mit dem Adressblock eines Briefs (Schweizerische Post) auf, als PDF oder CSV, für die Mandate, die der Benutzer sieht. ([REST](../../api/referenz/kontakte/contact_address_list.md)) |
| `contact_anonymise` | schreibend | atrion Administrator | Löscht die Personendaten eines Kontakts endgültig (Art. ([REST](../../api/referenz/kontakte/contact_anonymise.md)) |
| `contact_anonymise_preview` | lesend | atrion Administrator | Zeigt, was das Anonymisieren eines Kontakts leeren würde, was bleibt und warum, und jeden Grund, der dagegen spricht (laufender Mietvertrag, Aufbewahrung eines Mandats). ([REST](../../api/referenz/kontakte/contact_anonymise_preview.md)) |
| `contact_archive` | schreibend | atrion User | Archiviert einen Kontakt. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_birthday_list` | lesend | l10n_ch_person.group_personal_data | Listet die Geburtstage von Mietparteien, Eigentümerschaften und Mitgliedern in einem Zeitraum auf, als PDF oder CSV, für die Mandate, die der Benutzer sieht. ([REST](../../api/referenz/kontakte/contact_birthday_list.md)) |
| `contact_create` | schreibend | atrion User | Legt einen Kontakt an. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_data_report` | schreibend | atrion_privacy.group_person_export | Erstellt die vollständige Auskunft über eine Person nach Art. ([REST](../../api/referenz/kontakte/contact_data_report.md)) |
| `contact_merge` | schreibend | atrion Administrator | Führt Duplikate mit der Zusammenführung von Odoo zu einem Kontakt zusammen: Mitgliedschaften, Adressen, Kommunikation, Bankkonten, Mandate und Verlauf gehen an den Kontakt, der bleibt, die Duplikate werden gelöscht. ([REST](../../api/referenz/kontakte/contact_merge.md)) |
| `contact_move` | schreibend | atrion User | Zügelt einen Kontakt ab einem Datum an eine neue Hauptadresse. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lesend | atrion User | Liest einen Kontakt über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lesend | atrion User | Sucht Kontakte nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_set_dispute_note` | schreibend | atrion_privacy.group_person_export | Markiert Angaben eines Kontakts als bestritten; null entfernt die Markierung. ([REST](../../api/referenz/kontakte/contact_set_dispute_note.md)) |
| `contact_update` | schreibend | atrion User | Ändert Felder des Kontakts. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `contact_update_from_zefix` | schreibend | atrion User | Aktualisiert ein Unternehmen aus ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister: nach seiner UID, sonst nach seinem Namen, wenn genau ein Eintrag genau diesen Namen trägt. ([REST](../../api/referenz/kontakte/contact_update_from_zefix.md)) |
| `address_archive` | schreibend | atrion User | Archiviert eine Adresse. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | schreibend | atrion User | Legt eine Adresse an. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lesend | atrion User | Liest eine Adresse über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lesend | atrion User | Sucht Adressen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | schreibend | atrion User | Ändert Felder der Adresse. ([REST](../../api/referenz/kontakte/address_update.md)) |
| `relation_correct` | schreibend | atrion User | Korrigiert Art oder Daten einer Beziehung nachträglich, mit einer Pflichtnotiz. ([REST](../../api/referenz/kontakte/relation_correct.md)) |
| `relation_create` | schreibend | atrion User | Legt eine Beziehung an. ([REST](../../api/referenz/kontakte/relation_create.md)) |
| `relation_end` | schreibend | atrion User | Beendet eine Beziehung auf ein Datum, mit einem Grund. ([REST](../../api/referenz/kontakte/relation_end.md)) |
| `relation_read` | lesend | atrion User | Liest eine Beziehung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/kontakte/relation_read.md)) |
| `relation_search` | lesend | atrion User | Sucht Beziehungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/kontakte/relation_search.md)) |
| `relation_update` | schreibend | atrion User | Ändert Felder der Beziehung. ([REST](../../api/referenz/kontakte/relation_update.md)) |
| `communication_normalize` | lesend | atrion User | Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim Speichern eines Kontakts ablegt: Nummern in E.164 nach dem Land, E-Mail-Adressen in Kleinbuchstaben. ([REST](../../api/referenz/kontakte/communication_normalize.md)) |
