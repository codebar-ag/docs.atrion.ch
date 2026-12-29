---
description: "atrion API reference: Data quality. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Data quality

Run data checks and read, take or dismiss their findings.

<div class="atrion-karten" markdown>
[**quality_check_search** `GET /quality_checks` Searches quality checks by filter, free text and sort.](quality_check_search.md)
[**quality_check_read** `GET /quality_checks/{id}` Reads one data check by its id with all fields the API shows.](quality_check_read.md)
[**quality_check_update** `PATCH /quality_checks/{id}` Changes fields of a data check.](quality_check_update.md)
[**quality_check_run** `POST /quality_checks/{id}/run` Runs a data check, also one that is switched off.](quality_check_run.md)
[**quality_finding_search** `GET /quality_findings` Searches quality findings by filter, free text and sort.](quality_finding_search.md)
[**quality_finding_read** `GET /quality_findings/{id}` Reads one finding of a data check by its id with all fields the API shows.](quality_finding_read.md)
[**quality_finding_apply** `POST /quality_findings/{id}/apply` Takes the proposal of a finding whose next_step is apply, through the operation a user would run (e.g. contact.update), and closes the finding.](quality_finding_apply.md)
[**quality_finding_ignore** `POST /quality_findings/{id}/ignore` Dismisses an active finding: it stays out of the open list as long as a run finds it with the same facts.](quality_finding_ignore.md)
[**quality_finding_reopen** `POST /quality_findings/{id}/reopen` Makes a dismissed finding active again.](quality_finding_reopen.md)
</div>
