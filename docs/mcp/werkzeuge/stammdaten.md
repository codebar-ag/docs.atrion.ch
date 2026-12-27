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
| `building_archive` | schreibend | atrion Administrator | Archiviert ein Gebäude. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | schreibend | atrion User | Legt ein Gebäude an. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | schreibend | atrion User | Sucht ein Gebäude im eidgenössischen Gebäude- und Wohnungsregister (GWR): nach seiner EGID, wenn gesetzt, sonst nach Strasse, Nummer und Postleitzahl. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | lesend | atrion User | Liest ein Gebäude über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | lesend | atrion User | Sucht Gebäude nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | schreibend | atrion User | Ändert Felder des Gebäudes. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | schreibend | atrion User | Schlägt die EWID der Objekte eines Gebäudes vor, deren Art eine EWID hat und die noch keine haben: Die Wohnungen des GWR zur EGID des Gebäudes werden mit jedem Objekt nach Stockwerk, Zimmern, Fläche (±5 %) und Wohnungsnummer verglichen. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `document_type_read` | lesend | atrion User | Liest eine Dokumentart über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | lesend | atrion User | Sucht Dokumentarten nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `address_check` | lesend | atrion User | Prüft Adressen gegen das Strassenverzeichnis der Post: PLZ, Strasse und Hausnummer, tolerant gegenüber Abkürzungen (Str., St.), Akzenten und kleinen Tippfehlern, mit der Schreibweise der Post. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | lesend | atrion User | Findet die Bank einer Schweizer oder Liechtensteiner IBAN im Bankenstamm von SIX: den Eintrag ihrer IID, die Bank, deren Angaben gelten (die Nachfolgerin einer fusionierten Bank, die Inhaberin einer QR-IID), und einen Hinweis für QR-IBAN sowie fusionierte, ungültige und unbekannte Banken. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lesend | atrion User | Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, Bezeichnungen auf Deutsch, Französisch, Italienisch und Englisch, Position und Aktiv-Kennzeichen. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | lesend | atrion User | Die zwei Zahlen, auf denen ein Mietzins in der Schweiz beruht, für einen Tag: der gültige Referenzzinssatz und der letzte publizierte Landesindex der Konsumentenpreise. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | lesend | atrion User | Die Angaben eines ZEFIX-Eintrags nach seiner UID, mit der Rechtsdomiziladresse. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lesend | atrion User | Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | schreibend | atrion Administrator | Archiviert eine Branche oder einen Beruf. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | schreibend | atrion Administrator | Legt eine Branche oder einen Beruf an. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lesend | atrion User | Liest eine Branche oder einen Beruf über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lesend | atrion User | Sucht Branchen und Berufe nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | schreibend | atrion Administrator | Ändert Felder der Branche oder des Berufs. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | lesend | atrion User | Liest eine Gemeinde über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lesend | atrion User | Sucht Gemeinden nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | schreibend | atrion User | Korrigiert Grund, Beginn, geplantes Ende oder «verfügbar ab» eines falsch erfassten Leerstands, mit einer Pflichtnotiz für seinen Verlauf. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | lesend | atrion User | Liest eine Belegung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | lesend | atrion User | Sucht Belegungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | schreibend | atrion Administrator | Korrigiert Anteil, Daten, Vermieter oder Endgrund eines falsch erfassten Eigentums, mit einer Pflichtnotiz. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | schreibend | atrion User | Legt ein Eigentum an. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | schreibend | atrion User | Beendet ein Eigentum an einem Tag mit einem Grund, bei Verkauf oder Erbschaft, wahlweise mit dem Nachfolger ab dem nächsten Tag. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | lesend | atrion User | Liest ein Eigentum über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | lesend | atrion User | Sucht Eigentumsverhältnisse nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `communication_normalize` | lesend | atrion User | Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim Speichern eines Kontakts ablegt: Nummern in E.164 nach dem Land, E-Mail-Adressen in Kleinbuchstaben. ([REST](../../api/referenz/stammdaten/communication_normalize.md)) |
| `postal_code_read` | lesend | atrion User | Liest eine Postleitzahl über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lesend | atrion User | Sucht Postleitzahlen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | schreibend | atrion User | Verwirft einen GWR-Vorschlag der Prüfliste, der nicht passt; das Gebäude oder Objekt bleibt ohne Vorschlag auf der Liste, bis es wieder gesucht wird. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | lesend | atrion User | Die Prüfliste der fehlenden GWR-Kennungen: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von Liegenschaften im Entwurf oder aktiv, je mit ihrem offenen Vorschlag aus building.gwr_lookup oder unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_search` | lesend | atrion User | Durchsucht das eidgenössische Gebäude- und Wohnungsregister (GWR) nach EGID oder nach Strasse, Hausnummer und PLZ, auch für ein Gebäude, das atrion noch nicht hat; ändert nichts. ([REST](../../api/referenz/stammdaten/gwr_search.md)) |
| `gwr_take` | schreibend | atrion User | Übernimmt einen GWR-Vorschlag der Prüfliste: bei einem Gebäude EGID, Baujahr und Geschosse wie building.gwr_lookup, bei einem Objekt die EWID und seine leeren Wohnungsnummern wie unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | schreibend | atrion Administrator | Aktiviert eine Liegenschaft im Entwurf: Ihr Mandat ist aktiv und ihre Adresse vollständig. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | schreibend | atrion Administrator | Archiviert eine Liegenschaft. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | schreibend | atrion User | Legt eine Liegenschaft an. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | schreibend | atrion Administrator | Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr Eigentum enden am selben Tag. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | lesend | atrion User | Liest eine Liegenschaft über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | lesend | atrion User | Sucht Liegenschaften nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | schreibend | atrion User | Ändert Felder der Liegenschaft. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `property_vat_share` | lesend | atrion User | Optierter Anteil einer Liegenschaft an einem Stichtag für die Vorsteuer, nach Fläche und nach Nettomiete. ([REST](../../api/referenz/stammdaten/property_vat_share.md)) |
| `street_read` | lesend | atrion User | Liest eine Strasse der Post über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | lesend | atrion User | Sucht Strassen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/street_search.md)) |
| `occupancy_split_vacancy` | schreibend | atrion User | Ändert den Leerstand eines Objekts ab einem Tag: Der Leerstand dieses Tages endet am Vortag, und ein neuer mit dem neuen Grund beginnt. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | schreibend | atrion Administrator | Archiviert ein Objekt ab einem Tag mit einem Grund: Seine Belegung endet am Vortag, und sein Status ist beendet. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | schreibend | atrion User | Legt ein Objekt an. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | schreibend | atrion User | Legt bis zu 500 Objekte auf einmal an, alle oder keines, z. B. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | lesend | atrion User | Liest ein Objekt über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | lesend | atrion User | Sucht Objekte nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | schreibend | atrion User | Ändert Felder des Objekts. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
| `unit_ownership_correct` | schreibend | atrion Administrator | Korrigiert Anteil, Daten oder Grund des Endes eines falsch erfassten Eigentums an einem Objekt, mit einer Pflichtnotiz. ([REST](../../api/referenz/stammdaten/unit_ownership_correct.md)) |
| `unit_ownership_create` | schreibend | atrion User | Legt einen Eigentümer eines Objekts an. ([REST](../../api/referenz/stammdaten/unit_ownership_create.md)) |
| `unit_ownership_end` | schreibend | atrion User | Wechselt den Eigentümer eines Objekts im Stockwerkeigentum: beendet das Eigentum an einem Tag mit einem Grund, optional mit der Nachfolge ab dem Folgetag. ([REST](../../api/referenz/stammdaten/unit_ownership_end.md)) |
| `unit_ownership_read` | lesend | atrion User | Liest einen Eigentümer eines Objekts über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/unit_ownership_read.md)) |
| `unit_ownership_search` | lesend | atrion User | Sucht Eigentümer der Objekte nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/unit_ownership_search.md)) |
