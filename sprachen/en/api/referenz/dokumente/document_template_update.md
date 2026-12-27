---
description: "atrion API document_template_update (PATCH /document_templates/{id}): Changes fields of a document template."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_update

`PATCH /api/atrion/v1/document_templates/{id}`

Changes fields of a document template. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `document_template_update` |
| Right | atrion User |
| Type | writing |
| Operation | `document_template.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | Name of the template. |
| `document_type` | Value: id or code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Type of the documents made from it. |
| `layout` | string: `letter`, `contract`, `list` |  | Layout: letter, contract or list. |
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` |  | Kind of record it is filled with; fixed once released. |
| `subject_de` | string |  | Title in German; without it the name. |
| `body_de` | string |  | German text as HTML. Placeholder: <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>; section shown only when KEY has a value or holds: <div class="o_atrion_section" data-oe-expression="KEY">…</div>. Keys: document_template.placeholders. |
| `subject_fr` | string |  | Title in French; without it the name. |
| `body_fr` | string |  | French text as HTML; when empty, the German one is used. |
| `subject_it` | string |  | Title in Italian; without it the name. |
| `body_it` | string |  | Italian text as HTML; when empty, the German one is used. |
| `subject_en` | string |  | Title in English; without it the name. |
| `body_en` | string |  | English text as HTML; when empty, the German one is used. |
| `enclosures` | List of Value: id or code |  | Enclosures that follow the text: ids of document_enclosure. The text names them with the placeholder document.enclosures. |
| `lease_types` | List of Value: id or code (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | For a template for leases: the lease types it is offered for, by id or code; empty: all. |
