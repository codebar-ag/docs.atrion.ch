---
description: "atrion API reference: Data protection. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Data protection

Record, check, answer and complete the requests of data subjects.

<div class="atrion-karten" markdown>
[**privacy_request_search** `GET /privacy_requests` Searches privacy requests by filter, free text and sort.](privacy_request_search.md)
[**privacy_request_create** `POST /privacy_requests` Creates a privacy request.](privacy_request_create.md)
[**privacy_request_read** `GET /privacy_requests/{id}` Reads one privacy request by its id with all fields the API shows.](privacy_request_read.md)
[**privacy_request_update** `PATCH /privacy_requests/{id}` Changes fields of a privacy request.](privacy_request_update.md)
[**privacy_request_archive** `POST /privacy_requests/{id}/archive` Archives a privacy request.](privacy_request_archive.md)
[**privacy_request_complete** `POST /privacy_requests/{id}/complete` Completes a request once its answer has been sent.](privacy_request_complete.md)
[**privacy_request_delete_mistake** `POST /privacy_requests/{id}/delete_mistake` Deletes a privacy request captured by mistake, for good: only while it was not answered.](privacy_request_delete_mistake.md)
[**privacy_request_refuse** `POST /privacy_requests/{id}/refuse` Refuses an open request with a reason, for example without proof of the identity.](privacy_request_refuse.md)
[**privacy_request_verify_identity** `POST /privacy_requests/{id}/verify_identity` Records how the identity of the person was checked.](privacy_request_verify_identity.md)
</div>
