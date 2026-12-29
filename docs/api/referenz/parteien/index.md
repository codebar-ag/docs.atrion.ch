---
description: "atrion API-Referenz: Parteien und Mitgliedschaften. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parteien und Mitgliedschaften

Parteien (Person, Firma, Gemeinschaft) und ihre Mitglieder mit Rolle und Anteil.

<div class="atrion-karten" markdown>
[**party_find_duplicates** `POST /op/party.find_duplicates` Findet vor dem Anlegen mögliche Duplikate: Kontakte über den normalisierten Namen mit PLZ, Geburtsdatum oder UID, und Gemeinschaften mit denselben Mitgliedern.](party_find_duplicates.md)
[**party_search** `GET /parties` Sucht Parteien nach Filter, Freitext und Sortierung.](party_search.md)
[**party_create** `POST /parties` Legt eine Partei an.](party_create.md)
[**party_read** `GET /parties/{id}` Liest eine Partei über die Id, mit allen Feldern, die die API zeigt.](party_read.md)
[**party_update** `PATCH /parties/{id}` Ändert Felder der Partei.](party_update.md)
[**party_archive** `POST /parties/{id}/archive` Archiviert eine Partei.](party_archive.md)
[**party_delete_mistake** `POST /parties/{id}/delete_mistake` Löscht eine irrtümlich erfasste Partei endgültig: nur solange kein Mandat, Mietvertrag, keine Kaution und keine Liegenschaft auf sie verweist, samt Mitgliedschaften und der Adresse einer Gemeinschaft.](party_delete_mistake.md)
[**party_move** `POST /parties/{id}/move` Zügelt eine Partei ab einem Datum an eine neue Adresse.](party_move.md)
[**membership_search** `GET /memberships` Sucht Mitgliedschaften nach Filter, Freitext und Sortierung.](membership_search.md)
[**membership_create** `POST /memberships` Legt eine Mitgliedschaft an.](membership_create.md)
[**membership_read** `GET /memberships/{id}` Liest eine Mitgliedschaft über die Id, mit allen Feldern, die die API zeigt.](membership_read.md)
[**membership_correct** `POST /memberships/{id}/correct` Korrigiert Daten, Anteil oder Rolle einer Mitgliedschaft nachträglich, mit einem Pflichtvermerk.](membership_correct.md)
[**membership_end** `POST /memberships/{id}/end` Beendet eine Mitgliedschaft an einem Datum mit einem Grund, wahlweise mit einer Nachfolge.](membership_end.md)
</div>
