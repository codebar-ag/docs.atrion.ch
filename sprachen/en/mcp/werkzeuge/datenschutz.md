---
description: "atrion MCP tools for Data protection: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Data protection

Record, check, answer and complete the requests of data subjects. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `privacy_request_archive` | writing | atrion_privacy.group_person_export | Archives a privacy request. ([REST](../../api/referenz/datenschutz/privacy_request_archive.md)) |
| `privacy_request_complete` | writing | atrion_privacy.group_person_export | Completes a request once its answer has been sent. ([REST](../../api/referenz/datenschutz/privacy_request_complete.md)) |
| `privacy_request_create` | writing | atrion_privacy.group_person_export | Creates a privacy request. ([REST](../../api/referenz/datenschutz/privacy_request_create.md)) |
| `privacy_request_delete_mistake` | writing | atrion Administrator | Deletes a privacy request captured by mistake, for good: only while it was not answered. ([REST](../../api/referenz/datenschutz/privacy_request_delete_mistake.md)) |
| `privacy_request_read` | reading | atrion_privacy.group_person_export | Reads one privacy request by its id with all fields the API shows. ([REST](../../api/referenz/datenschutz/privacy_request_read.md)) |
| `privacy_request_refuse` | writing | atrion_privacy.group_person_export | Refuses an open request with a reason, for example without proof of the identity. ([REST](../../api/referenz/datenschutz/privacy_request_refuse.md)) |
| `privacy_request_search` | reading | atrion_privacy.group_person_export | Searches privacy requests by filter, free text and sort. ([REST](../../api/referenz/datenschutz/privacy_request_search.md)) |
| `privacy_request_update` | writing | atrion_privacy.group_person_export | Changes fields of a privacy request. ([REST](../../api/referenz/datenschutz/privacy_request_update.md)) |
| `privacy_request_verify_identity` | writing | atrion_privacy.group_person_export | Records how the identity of the person was checked. ([REST](../../api/referenz/datenschutz/privacy_request_verify_identity.md)) |
