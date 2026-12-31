---
description: "atrion API-Referenz: Kontakte, Adressen und Beziehungen. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kontakte, Adressen und Beziehungen

Personen und Firmen mit ihren weiteren Adressen und den Beziehungen zwischen ihnen, zum Beispiel einer Beistandschaft.

<div class="atrion-karten" markdown>
[**contact_search** `GET /contacts` Sucht Kontakte nach Filter, Freitext und Sortierung.](contact_search.md)
[**contact_create** `POST /contacts` Legt einen Kontakt an.](contact_create.md)
[**contact_read** `GET /contacts/{id}` Liest einen Kontakt über die Id, mit allen Feldern, die die API zeigt.](contact_read.md)
[**contact_update** `PATCH /contacts/{id}` Ändert Felder des Kontakts.](contact_update.md)
[**contact_anonymise** `POST /contacts/{id}/anonymise` Löscht die Personendaten eines Kontakts endgültig (Art.](contact_anonymise.md)
[**contact_anonymise_preview** `POST /contacts/{id}/anonymise_preview` Zeigt, was das Anonymisieren eines Kontakts leeren würde, was bleibt und warum, und jeden Grund, der dagegen spricht (laufender Mietvertrag, Aufbewahrung eines Mandats).](contact_anonymise_preview.md)
[**contact_archive** `POST /contacts/{id}/archive` Archiviert einen Kontakt.](contact_archive.md)
[**contact_data_report** `POST /contacts/{id}/data_report` Erstellt die vollständige Auskunft über eine Person nach Art.](contact_data_report.md)
[**contact_merge** `POST /contacts/{id}/merge` Führt Duplikate mit der Zusammenführung von Odoo zu einem Kontakt zusammen: Mitgliedschaften, Adressen, Kommunikation, Bankkonten, Mandate und Verlauf gehen an den Kontakt, der bleibt, die Duplikate werden gelöscht.](contact_merge.md)
[**contact_move** `POST /contacts/{id}/move` Zügelt einen Kontakt ab einem Datum an eine neue Hauptadresse.](contact_move.md)
[**contact_set_dispute_note** `POST /contacts/{id}/set_dispute_note` Markiert Angaben eines Kontakts als bestritten; null entfernt die Markierung.](contact_set_dispute_note.md)
[**contact_update_from_zefix** `POST /contacts/{id}/update_from_zefix` Aktualisiert ein Unternehmen aus ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister: nach seiner UID, sonst nach seinem Namen, wenn genau ein Eintrag genau diesen Namen trägt.](contact_update_from_zefix.md)
[**contact_address_list** `POST /op/contact.address_list` Listet Mietparteien, Eigentümerschaften und Mitglieder mit dem Adressblock eines Briefs (Schweizerische Post) auf, als PDF oder CSV, für die Mandate, die der Benutzer sieht.](contact_address_list.md)
[**contact_birthday_list** `POST /op/contact.birthday_list` Listet die Geburtstage von Mietparteien, Eigentümerschaften und Mitgliedern in einem Zeitraum auf, als PDF oder CSV, für die Mandate, die der Benutzer sieht.](contact_birthday_list.md)
[**address_search** `GET /addresses` Sucht Adressen nach Filter, Freitext und Sortierung.](address_search.md)
[**address_create** `POST /addresses` Legt eine Adresse an.](address_create.md)
[**address_read** `GET /addresses/{id}` Liest eine Adresse über die Id, mit allen Feldern, die die API zeigt.](address_read.md)
[**address_update** `PATCH /addresses/{id}` Ändert Felder der Adresse.](address_update.md)
[**address_archive** `POST /addresses/{id}/archive` Archiviert eine Adresse.](address_archive.md)
[**relation_search** `GET /relations` Sucht Beziehungen nach Filter, Freitext und Sortierung.](relation_search.md)
[**relation_create** `POST /relations` Legt eine Beziehung an.](relation_create.md)
[**relation_read** `GET /relations/{id}` Liest eine Beziehung über die Id, mit allen Feldern, die die API zeigt.](relation_read.md)
[**relation_update** `PATCH /relations/{id}` Ändert Felder der Beziehung.](relation_update.md)
[**relation_correct** `POST /relations/{id}/correct` Korrigiert Art oder Daten einer Beziehung nachträglich, mit einer Pflichtnotiz.](relation_correct.md)
[**relation_end** `POST /relations/{id}/end` Beendet eine Beziehung auf ein Datum, mit einem Grund.](relation_end.md)
[**communication_normalize** `POST /op/communication.normalize` Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim Speichern eines Kontakts ablegt: Nummern in E.164 nach dem Land, E-Mail-Adressen in Kleinbuchstaben.](communication_normalize.md)
</div>
