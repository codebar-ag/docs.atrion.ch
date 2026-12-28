---
description: "MCP-Werkzeuge von atrion für Datenschutz: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Datenschutz

Begehren betroffener Personen erfassen, prüfen, beantworten und abschliessen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `privacy_request_archive` | schreibend | atrion_privacy.group_person_export | Archiviert ein Datenschutzbegehren. ([REST](../../api/referenz/datenschutz/privacy_request_archive.md)) |
| `privacy_request_complete` | schreibend | atrion_privacy.group_person_export | Schliesst ein Begehren ab, sobald die Antwort versandt ist. ([REST](../../api/referenz/datenschutz/privacy_request_complete.md)) |
| `privacy_request_create` | schreibend | atrion_privacy.group_person_export | Legt ein Datenschutzbegehren an. ([REST](../../api/referenz/datenschutz/privacy_request_create.md)) |
| `privacy_request_delete_mistake` | schreibend | atrion Administrator | Löscht ein irrtümlich erfasstes Datenschutzbegehren endgültig: nur solange es nicht beantwortet ist. ([REST](../../api/referenz/datenschutz/privacy_request_delete_mistake.md)) |
| `privacy_request_read` | lesend | atrion_privacy.group_person_export | Liest ein Datenschutzbegehren über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/datenschutz/privacy_request_read.md)) |
| `privacy_request_refuse` | schreibend | atrion_privacy.group_person_export | Lehnt ein offenes Begehren mit einem Grund ab, zum Beispiel ohne Nachweis der Identität. ([REST](../../api/referenz/datenschutz/privacy_request_refuse.md)) |
| `privacy_request_search` | lesend | atrion_privacy.group_person_export | Sucht Datenschutzbegehren nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/datenschutz/privacy_request_search.md)) |
| `privacy_request_update` | schreibend | atrion_privacy.group_person_export | Ändert Felder des Datenschutzbegehrens. ([REST](../../api/referenz/datenschutz/privacy_request_update.md)) |
| `privacy_request_verify_identity` | schreibend | atrion_privacy.group_person_export | Hält fest, wie die Identität der Person geprüft wurde. ([REST](../../api/referenz/datenschutz/privacy_request_verify_identity.md)) |
