---
description: "atrion API-Referenz: Datenqualität. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Datenqualität

Datenprüfungen ausführen und ihre Befunde lesen, übernehmen oder verwerfen.

<div class="atrion-karten" markdown>
[**quality_check_search** `GET /quality_checks` Sucht Datenprüfungen nach Filter, Freitext und Sortierung.](quality_check_search.md)
[**quality_check_read** `GET /quality_checks/{id}` Liest eine Datenprüfung über die Id, mit allen Feldern, die die API zeigt.](quality_check_read.md)
[**quality_check_update** `PATCH /quality_checks/{id}` Ändert Felder der Datenprüfung.](quality_check_update.md)
[**quality_check_run** `POST /quality_checks/{id}/run` Führt eine Datenprüfung aus, auch eine ausgeschaltete.](quality_check_run.md)
[**quality_finding_search** `GET /quality_findings` Sucht Befunde nach Filter, Freitext und Sortierung.](quality_finding_search.md)
[**quality_finding_read** `GET /quality_findings/{id}` Liest einen Befund einer Datenprüfung über die Id, mit allen Feldern, die die API zeigt.](quality_finding_read.md)
[**quality_finding_apply** `POST /quality_findings/{id}/apply` Übernimmt den Vorschlag eines Befunds, dessen next_step apply ist, über die Operation, die auch eine Person nähme (z. B. contact.update), und schliesst den Befund.](quality_finding_apply.md)
[**quality_finding_ignore** `POST /quality_findings/{id}/ignore` Verwirft einen aktiven Befund: Er bleibt aus der offenen Liste, solange ihn ein Lauf mit denselben Tatsachen findet.](quality_finding_ignore.md)
[**quality_finding_reopen** `POST /quality_findings/{id}/reopen` Macht einen verworfenen Befund wieder aktiv.](quality_finding_reopen.md)
</div>
