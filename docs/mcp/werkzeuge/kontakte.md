---
description: "MCP-Werkzeuge von atrion für Kontakte und Adressen: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kontakte und Adressen

Personen und Firmen mit ihren weiteren Adressen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `contact_archive` | schreibend | atrion Administrator | Archiviert einen Kontakt. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | schreibend | atrion User | Legt einen Kontakt an. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_merge` | schreibend | atrion Administrator | Führt Duplikate mit der Zusammenführung von Odoo zu einem Kontakt zusammen: Mitgliedschaften, Adressen, Kommunikation, Bankkonten, Mandate und Verlauf gehen an den Kontakt, der bleibt, die Duplikate werden gelöscht. ([REST](../../api/referenz/kontakte/contact_merge.md)) |
| `contact_move` | schreibend | atrion User | Zügelt einen Kontakt ab einem Datum an eine neue Hauptadresse. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lesend | atrion User | Liest einen Kontakt über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lesend | atrion User | Sucht Kontakte nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | schreibend | atrion User | Ändert Felder des Kontakts. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `contact_update_from_zefix` | schreibend | atrion User | Aktualisiert ein Unternehmen aus ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister: nach seiner UID, sonst nach seinem Namen, wenn genau ein Eintrag genau diesen Namen trägt. ([REST](../../api/referenz/kontakte/contact_update_from_zefix.md)) |
| `address_archive` | schreibend | atrion User | Archiviert eine Adresse. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | schreibend | atrion User | Legt eine Adresse an. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lesend | atrion User | Liest eine Adresse über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lesend | atrion User | Sucht Adressen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | schreibend | atrion User | Ändert Felder der Adresse. ([REST](../../api/referenz/kontakte/address_update.md)) |
