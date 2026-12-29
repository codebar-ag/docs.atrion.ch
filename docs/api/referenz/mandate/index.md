---
description: "atrion API-Referenz: Mandate. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandate

Mandate anlegen, suchen, ändern und durch ihren Lebenslauf führen.

<div class="atrion-karten" markdown>
[**mandate_search** `GET /mandates` Sucht Mandate nach Filter, Freitext und Sortierung.](mandate_search.md)
[**mandate_create** `POST /mandates` Legt ein Mandat an.](mandate_create.md)
[**mandate_read** `GET /mandates/{id}` Liest ein Mandat über die Id, mit allen Feldern, die die API zeigt.](mandate_read.md)
[**mandate_update** `PATCH /mandates/{id}` Ändert Felder des Mandats.](mandate_update.md)
[**mandate_activate** `POST /mandates/{id}/activate` Aktiviert ein Mandat im Entwurf, nachdem seine Grunddaten (Name, Adresse, Beginn) geprüft sind.](mandate_activate.md)
[**mandate_archive** `POST /mandates/{id}/archive` Archiviert ein Mandat.](mandate_archive.md)
[**mandate_delete_mistake** `POST /mandates/{id}/delete_mistake` Löscht ein irrtümlich erfasstes Mandat endgültig: nur einen Entwurf ohne Liegenschaften und Dokumente; seine Firma bleibt archiviert bestehen.](mandate_delete_mistake.md)
[**mandate_reactivate** `POST /mandates/{id}/reactivate` Nimmt eine Kündigung zurück oder macht ein archiviertes Mandat wieder aktiv.](mandate_reactivate.md)
[**mandate_request_activation** `POST /mandates/{id}/request_activation` Bittet die für seine Teams verantwortlichen Administratoren, sonst alle, ein Mandat im Entwurf zu prüfen und zu aktivieren: je eine Aufgabe.](mandate_request_activation.md)
[**mandate_terminate** `POST /mandates/{id}/terminate` Kündigt ein aktives Mandat auf date_end, den letzten Tag seiner Verwaltung.](mandate_terminate.md)
</div>
