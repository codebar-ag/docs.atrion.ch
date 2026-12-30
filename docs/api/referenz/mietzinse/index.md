---
description: "atrion API-Referenz: Mietzinse. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mietzinse

Soll-Mietzinse der Objekte, der Referenzzinssatz und der Landesindex der Konsumentenpreise.

<div class="atrion-karten" markdown>
[**target_rent_create_from_leases** `POST /op/target_rent.create_from_leases` Übernimmt die Mietzinse der heutigen Mietverträge ab heute als Soll-Mietzinse, für bis zu 500 Objekte auf einmal, alle oder keines.](target_rent_create_from_leases.md)
[**target_rent_create_many** `POST /op/target_rent.create_many` Legt bis zu 500 Soll-Mietzinse auf einmal an, alle oder keinen, z. B. jene einer Liegenschaft oder einer Übernahme aus einem anderen System.](target_rent_create_many.md)
[**target_rent_preview_from_leases** `POST /op/target_rent.preview_from_leases` Zeigt, welche Soll-Mietzinse target_rent.create_from_leases anlegen würde und welche Objekte es warum so lässt, wie sie sind.](target_rent_preview_from_leases.md)
[**target_rent_search** `GET /target_rents` Sucht Soll-Mietzinse nach Filter, Freitext und Sortierung.](target_rent_search.md)
[**target_rent_create** `POST /target_rents` Legt einen Soll-Mietzins an.](target_rent_create.md)
[**target_rent_read** `GET /target_rents/{id}` Liest einen Soll-Mietzins über die Id, mit allen Feldern, die die API zeigt.](target_rent_read.md)
[**target_rent_correct** `POST /target_rents/{id}/correct` Korrigiert Daten oder Beträge eines falsch erfassten Soll-Mietzinses, mit einem Vermerk, der Pflicht ist.](target_rent_correct.md)
[**target_rent_delete_mistake** `POST /target_rents/{id}/delete_mistake` Löscht einen irrtümlich erfassten Soll-Mietzins endgültig: Nichts verweist auf einen Soll-Mietzins.](target_rent_delete_mistake.md)
[**target_rent_end** `POST /target_rents/{id}/end` Beendet einen Soll-Mietzins ohne neuen, z. B. wenn die Eigentümerschaft das Objekt selbst nutzt.](target_rent_end.md)
[**reference_rate_search** `GET /reference_rates` Sucht Referenzzinssätze nach Filter, Freitext und Sortierung.](reference_rate_search.md)
[**reference_rate_create** `POST /reference_rates` Legt einen Referenzzinssatz an.](reference_rate_create.md)
[**reference_rate_read** `GET /reference_rates/{id}` Liest einen Referenzzinssatz über die Id, mit allen Feldern, die die API zeigt.](reference_rate_read.md)
[**reference_rate_update** `PATCH /reference_rates/{id}` Ändert Felder des Referenzzinssatzes.](reference_rate_update.md)
[**reference_rate_archive** `POST /reference_rates/{id}/archive` Archiviert einen Referenzzinssatz.](reference_rate_archive.md)
[**price_index_search** `GET /price_indexes` Sucht Werte des Landesindex der Konsumentenpreise nach Filter, Freitext und Sortierung.](price_index_search.md)
[**price_index_create** `POST /price_indexes` Legt einen Wert des Landesindex der Konsumentenpreise an.](price_index_create.md)
[**price_index_read** `GET /price_indexes/{id}` Liest einen Wert des Landesindex der Konsumentenpreise über die Id, mit allen Feldern, die die API zeigt.](price_index_read.md)
[**price_index_update** `PATCH /price_indexes/{id}` Ändert Felder des Landesindex der Konsumentenpreise.](price_index_update.md)
[**price_index_archive** `POST /price_indexes/{id}/archive` Archiviert einen Wert des Landesindex der Konsumentenpreise.](price_index_archive.md)
</div>
