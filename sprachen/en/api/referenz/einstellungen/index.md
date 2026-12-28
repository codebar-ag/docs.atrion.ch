---
description: "atrion API reference: Settings. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Settings

Read, change and reset the settings of atrion, also for a single mandate.

<div class="atrion-karten" markdown>
[**setting_search** `GET /settings` Searches settings by filter, free text and sort.](setting_search.md)
[**setting_read** `GET /settings/{id}` Reads one setting by its id with all fields the API shows.](setting_read.md)
[**setting_update** `PATCH /settings/{id}` Changes fields of a setting.](setting_update.md)
[**setting_reset** `POST /settings/{id}/reset` Resets a setting to its default, or with mandate removes the own value of that mandate.](setting_reset.md)
</div>
