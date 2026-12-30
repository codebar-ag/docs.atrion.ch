---
description: "MCP-Werkzeuge von atrion für Mietzinse: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mietzinse

Soll-Mietzinse der Objekte, der Referenzzinssatz und der Landesindex der Konsumentenpreise. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `target_rent_correct` | schreibend | atrion User | Korrigiert Daten oder Beträge eines falsch erfassten Soll-Mietzinses, mit einem Vermerk, der Pflicht ist. ([REST](../../api/referenz/mietzinse/target_rent_correct.md)) |
| `target_rent_create` | schreibend | atrion User | Legt einen Soll-Mietzins an. ([REST](../../api/referenz/mietzinse/target_rent_create.md)) |
| `target_rent_create_from_leases` | schreibend | atrion User | Übernimmt die Mietzinse der heutigen Mietverträge ab heute als Soll-Mietzinse, für bis zu 500 Objekte auf einmal, alle oder keines. ([REST](../../api/referenz/mietzinse/target_rent_create_from_leases.md)) |
| `target_rent_create_many` | schreibend | atrion User | Legt bis zu 500 Soll-Mietzinse auf einmal an, alle oder keinen, z. B. jene einer Liegenschaft oder einer Übernahme aus einem anderen System. ([REST](../../api/referenz/mietzinse/target_rent_create_many.md)) |
| `target_rent_delete_mistake` | schreibend | atrion Administrator | Löscht einen irrtümlich erfassten Soll-Mietzins endgültig: Nichts verweist auf einen Soll-Mietzins. ([REST](../../api/referenz/mietzinse/target_rent_delete_mistake.md)) |
| `target_rent_end` | schreibend | atrion User | Beendet einen Soll-Mietzins ohne neuen, z. B. wenn die Eigentümerschaft das Objekt selbst nutzt. ([REST](../../api/referenz/mietzinse/target_rent_end.md)) |
| `target_rent_preview_from_leases` | lesend | atrion User | Zeigt, welche Soll-Mietzinse target_rent.create_from_leases anlegen würde und welche Objekte es warum so lässt, wie sie sind. ([REST](../../api/referenz/mietzinse/target_rent_preview_from_leases.md)) |
| `target_rent_read` | lesend | atrion User | Liest einen Soll-Mietzins über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietzinse/target_rent_read.md)) |
| `target_rent_search` | lesend | atrion User | Sucht Soll-Mietzinse nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietzinse/target_rent_search.md)) |
| `reference_rate_archive` | schreibend | atrion Administrator | Archiviert einen Referenzzinssatz. ([REST](../../api/referenz/mietzinse/reference_rate_archive.md)) |
| `reference_rate_create` | schreibend | atrion Administrator | Legt einen Referenzzinssatz an. ([REST](../../api/referenz/mietzinse/reference_rate_create.md)) |
| `reference_rate_read` | lesend | atrion User | Liest einen Referenzzinssatz über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietzinse/reference_rate_read.md)) |
| `reference_rate_search` | lesend | atrion User | Sucht Referenzzinssätze nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietzinse/reference_rate_search.md)) |
| `reference_rate_update` | schreibend | atrion Administrator | Ändert Felder des Referenzzinssatzes. ([REST](../../api/referenz/mietzinse/reference_rate_update.md)) |
| `price_index_archive` | schreibend | atrion Administrator | Archiviert einen Wert des Landesindex der Konsumentenpreise. ([REST](../../api/referenz/mietzinse/price_index_archive.md)) |
| `price_index_create` | schreibend | atrion Administrator | Legt einen Wert des Landesindex der Konsumentenpreise an. ([REST](../../api/referenz/mietzinse/price_index_create.md)) |
| `price_index_read` | lesend | atrion User | Liest einen Wert des Landesindex der Konsumentenpreise über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietzinse/price_index_read.md)) |
| `price_index_search` | lesend | atrion User | Sucht Werte des Landesindex der Konsumentenpreise nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietzinse/price_index_search.md)) |
| `price_index_update` | schreibend | atrion Administrator | Ändert Felder des Landesindex der Konsumentenpreise. ([REST](../../api/referenz/mietzinse/price_index_update.md)) |
