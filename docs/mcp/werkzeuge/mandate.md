---
description: "MCP-Werkzeuge von atrion für Mandate: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandate

Mandate anlegen, suchen, ändern und durch ihren Lebenslauf führen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `mandate_activate` | schreibend | atrion Administrator | Aktiviert ein Mandat im Entwurf, nachdem seine Grunddaten (Name, Adresse, Beginn) geprüft sind. ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | schreibend | atrion Administrator | Archiviert ein Mandat. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | schreibend | atrion User | Legt ein Mandat an. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_delete_mistake` | schreibend | atrion Administrator | Löscht ein irrtümlich erfasstes Mandat endgültig: nur einen Entwurf ohne Liegenschaften und Dokumente; seine Firma bleibt archiviert bestehen. ([REST](../../api/referenz/mandate/mandate_delete_mistake.md)) |
| `mandate_reactivate` | schreibend | atrion Administrator | Nimmt eine Kündigung zurück oder macht ein archiviertes Mandat wieder aktiv. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | lesend | atrion User | Liest ein Mandat über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_request_activation` | schreibend | atrion User | Bittet die für seine Teams verantwortlichen Administratoren, sonst alle, ein Mandat im Entwurf zu prüfen und zu aktivieren: je eine Aufgabe. ([REST](../../api/referenz/mandate/mandate_request_activation.md)) |
| `mandate_search` | lesend | atrion User | Sucht Mandate nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | schreibend | atrion Administrator | Kündigt ein aktives Mandat auf date_end, den letzten Tag seiner Verwaltung. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | schreibend | atrion User | Ändert Felder des Mandats. ([REST](../../api/referenz/mandate/mandate_update.md)) |
