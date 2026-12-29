---
description: "MCP-Werkzeuge von atrion für Datenqualität: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Datenqualität

Datenprüfungen ausführen und ihre Befunde lesen, übernehmen oder verwerfen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `quality_check_read` | lesend | atrion Administrator | Liest eine Datenprüfung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/datenqualitaet/quality_check_read.md)) |
| `quality_check_run` | schreibend | atrion Administrator | Führt eine Datenprüfung aus, auch eine ausgeschaltete. ([REST](../../api/referenz/datenqualitaet/quality_check_run.md)) |
| `quality_check_search` | lesend | atrion Administrator | Sucht Datenprüfungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/datenqualitaet/quality_check_search.md)) |
| `quality_check_update` | schreibend | atrion Administrator | Ändert Felder der Datenprüfung. ([REST](../../api/referenz/datenqualitaet/quality_check_update.md)) |
| `quality_finding_apply` | schreibend | atrion User | Übernimmt den Vorschlag eines Befunds, dessen next_step apply ist, über die Operation, die auch eine Person nähme (z. B. contact.update), und schliesst den Befund. ([REST](../../api/referenz/datenqualitaet/quality_finding_apply.md)) |
| `quality_finding_ignore` | schreibend | atrion User | Verwirft einen aktiven Befund: Er bleibt aus der offenen Liste, solange ihn ein Lauf mit denselben Tatsachen findet. ([REST](../../api/referenz/datenqualitaet/quality_finding_ignore.md)) |
| `quality_finding_read` | lesend | atrion User | Liest einen Befund einer Datenprüfung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/datenqualitaet/quality_finding_read.md)) |
| `quality_finding_reopen` | schreibend | atrion User | Macht einen verworfenen Befund wieder aktiv. ([REST](../../api/referenz/datenqualitaet/quality_finding_reopen.md)) |
| `quality_finding_search` | lesend | atrion User | Sucht Befunde nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/datenqualitaet/quality_finding_search.md)) |
