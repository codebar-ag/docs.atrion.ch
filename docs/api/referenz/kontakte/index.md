---
description: "atrion API-Referenz: Kontakte und Adressen. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kontakte und Adressen

Personen und Firmen mit ihren weiteren Adressen.

<div class="atrion-karten" markdown>
[**contact_search** `GET /contacts` Sucht Kontakte nach Filter, Freitext und Sortierung.](contact_search.md)
[**contact_create** `POST /contacts` Legt einen Kontakt an.](contact_create.md)
[**contact_read** `GET /contacts/{id}` Liest einen Kontakt über die Id, mit allen Feldern, die die API zeigt.](contact_read.md)
[**contact_update** `PATCH /contacts/{id}` Ändert Felder des Kontakts.](contact_update.md)
[**contact_archive** `POST /contacts/{id}/archive` Archiviert einen Kontakt.](contact_archive.md)
[**contact_merge** `POST /contacts/{id}/merge` Führt Duplikate mit der Zusammenführung von Odoo zu einem Kontakt zusammen: Mitgliedschaften, Adressen, Kommunikation, Bankkonten, Mandate und Verlauf gehen an den Kontakt, der bleibt, die Duplikate werden gelöscht.](contact_merge.md)
[**contact_move** `POST /contacts/{id}/move` Zügelt einen Kontakt ab einem Datum an eine neue Hauptadresse.](contact_move.md)
[**contact_update_from_zefix** `POST /contacts/{id}/update_from_zefix` Aktualisiert ein Unternehmen aus ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister: nach seiner UID, sonst nach seinem Namen, wenn genau ein Eintrag genau diesen Namen trägt.](contact_update_from_zefix.md)
[**address_search** `GET /addresses` Sucht Adressen nach Filter, Freitext und Sortierung.](address_search.md)
[**address_create** `POST /addresses` Legt eine Adresse an.](address_create.md)
[**address_read** `GET /addresses/{id}` Liest eine Adresse über die Id, mit allen Feldern, die die API zeigt.](address_read.md)
[**address_update** `PATCH /addresses/{id}` Ändert Felder der Adresse.](address_update.md)
[**address_archive** `POST /addresses/{id}/archive` Archiviert eine Adresse.](address_archive.md)
</div>
