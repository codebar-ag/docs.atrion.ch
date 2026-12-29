---
description: "atrion API-Referenz: Portfolio. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Portfolio

Liegenschaften, Gebäude und Objekte mit Belegung und Eigentum, dazu der Abgleich mit dem GWR.

<div class="atrion-karten" markdown>
[**property_search** `GET /properties` Sucht Liegenschaften nach Filter, Freitext und Sortierung.](property_search.md)
[**property_create** `POST /properties` Legt eine Liegenschaft an.](property_create.md)
[**property_read** `GET /properties/{id}` Liest eine Liegenschaft über die Id, mit allen Feldern, die die API zeigt.](property_read.md)
[**property_update** `PATCH /properties/{id}` Ändert Felder der Liegenschaft.](property_update.md)
[**property_activate** `POST /properties/{id}/activate` Aktiviert eine Liegenschaft im Entwurf: Ihr Mandat ist aktiv und ihre Adresse vollständig.](property_activate.md)
[**property_archive** `POST /properties/{id}/archive` Archiviert eine Liegenschaft.](property_archive.md)
[**property_delete_mistake** `POST /properties/{id}/delete_mistake` Löscht eine irrtümlich erfasste Liegenschaft endgültig: nur einen Entwurf ohne Buchungen, samt Gebäuden, Objekten, Eigentümern und Kostenstelle.](property_delete_mistake.md)
[**property_end** `POST /properties/{id}/end` Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr Eigentum enden am selben Tag; ein Ende in der Zukunft ist bis dahin nur erfasst.](property_end.md)
[**property_reactivate** `POST /properties/{id}/reactivate` Nimmt das Ende einer Liegenschaft zurück, die nicht archiviert ist, auch ein Ende in der Zukunft: Sie ist im Entwurf oder aktiv wie vorher, mit Eigentum, Belegung und Soll-Mietzinsen, und die übergebenen Mietverträge laufen weiter wie vorher.](property_reactivate.md)
[**property_request_activation** `POST /properties/{id}/request_activation` Bittet die für ihre Teams verantwortlichen Administratoren, sonst alle, eine Liegenschaft im Entwurf zu prüfen und zu aktivieren: je eine Aufgabe.](property_request_activation.md)
[**property_vat_share** `POST /properties/{id}/vat_share` Optierter Anteil einer Liegenschaft an einem Stichtag für die Vorsteuer, nach Fläche und nach Nettomiete.](property_vat_share.md)
[**building_search** `GET /buildings` Sucht Gebäude nach Filter, Freitext und Sortierung.](building_search.md)
[**building_create** `POST /buildings` Legt ein Gebäude an.](building_create.md)
[**building_read** `GET /buildings/{id}` Liest ein Gebäude über die Id, mit allen Feldern, die die API zeigt.](building_read.md)
[**building_update** `PATCH /buildings/{id}` Ändert Felder des Gebäudes.](building_update.md)
[**building_archive** `POST /buildings/{id}/archive` Archiviert ein Gebäude.](building_archive.md)
[**building_gwr_lookup** `POST /buildings/{id}/gwr_lookup` Sucht ein Gebäude im eidgenössischen Gebäude- und Wohnungsregister (GWR): nach seiner EGID, wenn gesetzt, sonst nach Strasse, Nummer und Postleitzahl.](building_gwr_lookup.md)
[**unit_gwr_suggest** `POST /buildings/{id}/gwr_suggest` Schlägt die EWID der Objekte eines Gebäudes vor, deren Art eine EWID hat und die noch keine haben: Die Wohnungen des GWR zur EGID des Gebäudes werden mit jedem Objekt nach Stockwerk, Zimmern, Fläche (±5 %) und Wohnungsnummer verglichen.](unit_gwr_suggest.md)
[**unit_create_many** `POST /op/unit.create_many` Legt bis zu 500 Objekte auf einmal an, alle oder keines, z. B. ein neues Gebäude mit seinen Wohnungen und Parkplätzen.](unit_create_many.md)
[**unit_search** `GET /units` Sucht Objekte nach Filter, Freitext und Sortierung.](unit_search.md)
[**unit_create** `POST /units` Legt ein Objekt an.](unit_create.md)
[**unit_read** `GET /units/{id}` Liest ein Objekt über die Id, mit allen Feldern, die die API zeigt.](unit_read.md)
[**unit_update** `PATCH /units/{id}` Ändert Felder des Objekts.](unit_update.md)
[**unit_archive** `POST /units/{id}/archive` Archiviert ein Objekt mit seinem letzten Tag und einem Grund: Seine Belegung endet an diesem Tag, und sein Status ist beendet.](unit_archive.md)
[**occupancy_split_vacancy** `POST /units/{id}/split_vacancy` Ändert den Leerstand eines Objekts ab einem Tag: Der Leerstand dieses Tages endet am Vortag, und ein neuer mit dem neuen Grund beginnt.](occupancy_split_vacancy.md)
[**occupancy_search** `GET /occupancies` Sucht Belegungen nach Filter, Freitext und Sortierung.](occupancy_search.md)
[**occupancy_read** `GET /occupancies/{id}` Liest eine Belegung über die Id, mit allen Feldern, die die API zeigt.](occupancy_read.md)
[**occupancy_correct** `POST /occupancies/{id}/correct` Korrigiert Grund, Beginn, geplantes Ende oder «verfügbar ab» eines falsch erfassten Leerstands, mit einer Pflichtnotiz für seinen Verlauf.](occupancy_correct.md)
[**ownership_search** `GET /ownerships` Sucht Eigentumsverhältnisse nach Filter, Freitext und Sortierung.](ownership_search.md)
[**ownership_create** `POST /ownerships` Legt ein Eigentum an.](ownership_create.md)
[**ownership_read** `GET /ownerships/{id}` Liest ein Eigentum über die Id, mit allen Feldern, die die API zeigt.](ownership_read.md)
[**ownership_correct** `POST /ownerships/{id}/correct` Korrigiert Anteil, Daten, Vermieter oder Endgrund eines falsch erfassten Eigentums, mit einer Pflichtnotiz.](ownership_correct.md)
[**ownership_end** `POST /ownerships/{id}/end` Beendet ein Eigentum an einem Tag mit einem Grund, bei Verkauf oder Erbschaft, wahlweise mit dem Nachfolger ab dem nächsten Tag.](ownership_end.md)
[**unit_ownership_search** `GET /unit_ownerships` Sucht Eigentümer der Objekte nach Filter, Freitext und Sortierung.](unit_ownership_search.md)
[**unit_ownership_create** `POST /unit_ownerships` Legt einen Eigentümer eines Objekts an.](unit_ownership_create.md)
[**unit_ownership_read** `GET /unit_ownerships/{id}` Liest einen Eigentümer eines Objekts über die Id, mit allen Feldern, die die API zeigt.](unit_ownership_read.md)
[**unit_ownership_correct** `POST /unit_ownerships/{id}/correct` Korrigiert bei einem falsch erfassten Eigentum an einem Objekt Anteil, Daten, Grund des Endes oder ob die Eigentümerschaft selbst darin wohnt, mit einer Pflichtnotiz.](unit_ownership_correct.md)
[**unit_ownership_end** `POST /unit_ownerships/{id}/end` Wechselt den Eigentümer eines Objekts im Stockwerkeigentum: beendet das Eigentum an einem Tag mit einem Grund, optional mit der Nachfolge ab dem Folgetag.](unit_ownership_end.md)
[**gwr_missing** `POST /op/gwr.missing` Die Prüfliste der fehlenden GWR-Kennungen: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von Liegenschaften im Entwurf oder aktiv, je mit ihrem offenen Vorschlag aus building.gwr_lookup oder unit.gwr_suggest.](gwr_missing.md)
[**gwr_search** `POST /op/gwr.search` Durchsucht das eidgenössische Gebäude- und Wohnungsregister (GWR) nach EGID oder nach Strasse, Hausnummer und PLZ, auch für ein Gebäude, das atrion noch nicht hat; ändert nichts.](gwr_search.md)
[**gwr_take** `POST /op/gwr.take` Übernimmt einen GWR-Vorschlag der Prüfliste: bei einem Gebäude EGID, Baujahr und Geschosse wie building.gwr_lookup, bei einem Objekt die EWID und seine leeren Wohnungsnummern wie unit.gwr_suggest.](gwr_take.md)
</div>
