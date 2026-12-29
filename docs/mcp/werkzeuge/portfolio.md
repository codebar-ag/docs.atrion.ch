---
description: "MCP-Werkzeuge von atrion für Portfolio: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Portfolio

Liegenschaften, Gebäude und Objekte mit Belegung und Eigentum, dazu der Abgleich mit dem GWR. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `property_activate` | schreibend | atrion Administrator | Aktiviert eine Liegenschaft im Entwurf: Ihr Mandat ist aktiv und ihre Adresse vollständig. ([REST](../../api/referenz/portfolio/property_activate.md)) |
| `property_archive` | schreibend | atrion Administrator | Archiviert eine Liegenschaft. ([REST](../../api/referenz/portfolio/property_archive.md)) |
| `property_create` | schreibend | atrion User | Legt eine Liegenschaft an. ([REST](../../api/referenz/portfolio/property_create.md)) |
| `property_delete_mistake` | schreibend | atrion Administrator | Löscht eine irrtümlich erfasste Liegenschaft endgültig: nur einen Entwurf ohne Buchungen, samt Gebäuden, Objekten, Eigentümern und Kostenstelle. ([REST](../../api/referenz/portfolio/property_delete_mistake.md)) |
| `property_end` | schreibend | atrion Administrator | Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr Eigentum enden am selben Tag; ein Ende in der Zukunft ist bis dahin nur erfasst. ([REST](../../api/referenz/portfolio/property_end.md)) |
| `property_reactivate` | schreibend | atrion Administrator | Nimmt das Ende einer Liegenschaft zurück, die nicht archiviert ist, auch ein Ende in der Zukunft: Sie ist im Entwurf oder aktiv wie vorher, mit Eigentum, Belegung und Soll-Mietzinsen, und die übergebenen Mietverträge laufen weiter wie vorher. ([REST](../../api/referenz/portfolio/property_reactivate.md)) |
| `property_read` | lesend | atrion User | Liest eine Liegenschaft über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/portfolio/property_read.md)) |
| `property_request_activation` | schreibend | atrion User | Bittet die für ihre Teams verantwortlichen Administratoren, sonst alle, eine Liegenschaft im Entwurf zu prüfen und zu aktivieren: je eine Aufgabe. ([REST](../../api/referenz/portfolio/property_request_activation.md)) |
| `property_search` | lesend | atrion User | Sucht Liegenschaften nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/portfolio/property_search.md)) |
| `property_update` | schreibend | atrion User | Ändert Felder der Liegenschaft. ([REST](../../api/referenz/portfolio/property_update.md)) |
| `property_vat_share` | lesend | atrion User | Optierter Anteil einer Liegenschaft an einem Stichtag für die Vorsteuer, nach Fläche und nach Nettomiete. ([REST](../../api/referenz/portfolio/property_vat_share.md)) |
| `building_archive` | schreibend | atrion Administrator | Archiviert ein Gebäude. ([REST](../../api/referenz/portfolio/building_archive.md)) |
| `building_create` | schreibend | atrion User | Legt ein Gebäude an. ([REST](../../api/referenz/portfolio/building_create.md)) |
| `building_gwr_lookup` | schreibend | atrion User | Sucht ein Gebäude im eidgenössischen Gebäude- und Wohnungsregister (GWR): nach seiner EGID, wenn gesetzt, sonst nach Strasse, Nummer und Postleitzahl. ([REST](../../api/referenz/portfolio/building_gwr_lookup.md)) |
| `building_read` | lesend | atrion User | Liest ein Gebäude über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/portfolio/building_read.md)) |
| `building_search` | lesend | atrion User | Sucht Gebäude nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/portfolio/building_search.md)) |
| `building_update` | schreibend | atrion User | Ändert Felder des Gebäudes. ([REST](../../api/referenz/portfolio/building_update.md)) |
| `unit_gwr_suggest` | schreibend | atrion User | Schlägt die EWID der Objekte eines Gebäudes vor, deren Art eine EWID hat und die noch keine haben: Die Wohnungen des GWR zur EGID des Gebäudes werden mit jedem Objekt nach Stockwerk, Zimmern, Fläche (±5 %) und Wohnungsnummer verglichen. ([REST](../../api/referenz/portfolio/unit_gwr_suggest.md)) |
| `occupancy_split_vacancy` | schreibend | atrion User | Ändert den Leerstand eines Objekts ab einem Tag: Der Leerstand dieses Tages endet am Vortag, und ein neuer mit dem neuen Grund beginnt. ([REST](../../api/referenz/portfolio/occupancy_split_vacancy.md)) |
| `unit_archive` | schreibend | atrion Administrator | Archiviert ein Objekt mit seinem letzten Tag und einem Grund: Seine Belegung endet an diesem Tag, und sein Status ist beendet. ([REST](../../api/referenz/portfolio/unit_archive.md)) |
| `unit_create` | schreibend | atrion User | Legt ein Objekt an. ([REST](../../api/referenz/portfolio/unit_create.md)) |
| `unit_create_many` | schreibend | atrion User | Legt bis zu 500 Objekte auf einmal an, alle oder keines, z. B. ein neues Gebäude mit seinen Wohnungen und Parkplätzen. ([REST](../../api/referenz/portfolio/unit_create_many.md)) |
| `unit_read` | lesend | atrion User | Liest ein Objekt über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/portfolio/unit_read.md)) |
| `unit_search` | lesend | atrion User | Sucht Objekte nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/portfolio/unit_search.md)) |
| `unit_update` | schreibend | atrion User | Ändert Felder des Objekts. ([REST](../../api/referenz/portfolio/unit_update.md)) |
| `occupancy_correct` | schreibend | atrion User | Korrigiert Grund, Beginn, geplantes Ende oder «verfügbar ab» eines falsch erfassten Leerstands, mit einer Pflichtnotiz für seinen Verlauf. ([REST](../../api/referenz/portfolio/occupancy_correct.md)) |
| `occupancy_read` | lesend | atrion User | Liest eine Belegung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/portfolio/occupancy_read.md)) |
| `occupancy_search` | lesend | atrion User | Sucht Belegungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/portfolio/occupancy_search.md)) |
| `ownership_correct` | schreibend | atrion User | Korrigiert Anteil, Daten, Vermieter oder Endgrund eines falsch erfassten Eigentums, mit einer Pflichtnotiz. ([REST](../../api/referenz/portfolio/ownership_correct.md)) |
| `ownership_create` | schreibend | atrion User | Legt ein Eigentum an. ([REST](../../api/referenz/portfolio/ownership_create.md)) |
| `ownership_end` | schreibend | atrion User | Beendet ein Eigentum an einem Tag mit einem Grund, bei Verkauf oder Erbschaft, wahlweise mit dem Nachfolger ab dem nächsten Tag. ([REST](../../api/referenz/portfolio/ownership_end.md)) |
| `ownership_read` | lesend | atrion User | Liest ein Eigentum über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/portfolio/ownership_read.md)) |
| `ownership_search` | lesend | atrion User | Sucht Eigentumsverhältnisse nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/portfolio/ownership_search.md)) |
| `unit_ownership_correct` | schreibend | atrion User | Korrigiert bei einem falsch erfassten Eigentum an einem Objekt Anteil, Daten, Grund des Endes oder ob die Eigentümerschaft selbst darin wohnt, mit einer Pflichtnotiz. ([REST](../../api/referenz/portfolio/unit_ownership_correct.md)) |
| `unit_ownership_create` | schreibend | atrion User | Legt einen Eigentümer eines Objekts an. ([REST](../../api/referenz/portfolio/unit_ownership_create.md)) |
| `unit_ownership_end` | schreibend | atrion User | Wechselt den Eigentümer eines Objekts im Stockwerkeigentum: beendet das Eigentum an einem Tag mit einem Grund, optional mit der Nachfolge ab dem Folgetag. ([REST](../../api/referenz/portfolio/unit_ownership_end.md)) |
| `unit_ownership_read` | lesend | atrion User | Liest einen Eigentümer eines Objekts über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/portfolio/unit_ownership_read.md)) |
| `unit_ownership_search` | lesend | atrion User | Sucht Eigentümer der Objekte nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/portfolio/unit_ownership_search.md)) |
| `gwr_missing` | lesend | atrion User | Die Prüfliste der fehlenden GWR-Kennungen: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von Liegenschaften im Entwurf oder aktiv, je mit ihrem offenen Vorschlag aus building.gwr_lookup oder unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_missing.md)) |
| `gwr_search` | lesend | atrion User | Durchsucht das eidgenössische Gebäude- und Wohnungsregister (GWR) nach EGID oder nach Strasse, Hausnummer und PLZ, auch für ein Gebäude, das atrion noch nicht hat; ändert nichts. ([REST](../../api/referenz/portfolio/gwr_search.md)) |
| `gwr_take` | schreibend | atrion User | Übernimmt einen GWR-Vorschlag der Prüfliste: bei einem Gebäude EGID, Baujahr und Geschosse wie building.gwr_lookup, bei einem Objekt die EWID und seine leeren Wohnungsnummern wie unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_take.md)) |
