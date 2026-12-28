---
description: "atrion API-Referenz: Datenschutz. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Datenschutz

Begehren betroffener Personen erfassen, prüfen, beantworten und abschliessen.

<div class="atrion-karten" markdown>
[**privacy_request_search** `GET /privacy_requests` Sucht Datenschutzbegehren nach Filter, Freitext und Sortierung.](privacy_request_search.md)
[**privacy_request_create** `POST /privacy_requests` Legt ein Datenschutzbegehren an.](privacy_request_create.md)
[**privacy_request_read** `GET /privacy_requests/{id}` Liest ein Datenschutzbegehren über die Id, mit allen Feldern, die die API zeigt.](privacy_request_read.md)
[**privacy_request_update** `PATCH /privacy_requests/{id}` Ändert Felder des Datenschutzbegehrens.](privacy_request_update.md)
[**privacy_request_archive** `POST /privacy_requests/{id}/archive` Archiviert ein Datenschutzbegehren.](privacy_request_archive.md)
[**privacy_request_complete** `POST /privacy_requests/{id}/complete` Schliesst ein Begehren ab, sobald die Antwort versandt ist.](privacy_request_complete.md)
[**privacy_request_delete_mistake** `POST /privacy_requests/{id}/delete_mistake` Löscht ein irrtümlich erfasstes Datenschutzbegehren endgültig: nur solange es nicht beantwortet ist.](privacy_request_delete_mistake.md)
[**privacy_request_refuse** `POST /privacy_requests/{id}/refuse` Lehnt ein offenes Begehren mit einem Grund ab, zum Beispiel ohne Nachweis der Identität.](privacy_request_refuse.md)
[**privacy_request_verify_identity** `POST /privacy_requests/{id}/verify_identity` Hält fest, wie die Identität der Person geprüft wurde.](privacy_request_verify_identity.md)
</div>
