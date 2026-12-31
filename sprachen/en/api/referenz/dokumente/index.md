---
description: "atrion API reference: Documents and templates. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Documents and templates

File, find and download documents, generate them from templates and maintain the templates.

<div class="atrion-karten" markdown>
[**document_search** `GET /documents` Searches documents by filter, free text and sort.](document_search.md)
[**document_create** `POST /documents` Creates a document.](document_create.md)
[**document_read** `GET /documents/{id}` Reads one document by its id with all fields the API shows.](document_read.md)
[**document_update** `PATCH /documents/{id}` Changes fields of a document.](document_update.md)
[**document_add_signed** `POST /documents/{id}/add_signed` Adds the scan of the signed document to a generated document, with the same reference.](document_add_signed.md)
[**document_archive** `POST /documents/{id}/archive` Archives a document.](document_archive.md)
[**document_download** `POST /documents/{id}/download` Returns the file of a document, the current version or the one atrion generated, in base64.](document_download.md)
[**document_link** `POST /documents/{id}/link` Links a document to further records of its mandate, e.g. the house rules of a property to a unit.](document_link.md)
[**document_read_again** `POST /documents/{id}/read_again` Reads the text of a document anew, within minutes in the background, e.g. after the AI provider for scans was down or the recognition of scans was switched on.](document_read_again.md)
[**document_text** `POST /documents/{id}/text` Reads the text of a document, e.g. of a PDF, in parts of 8000 characters.](document_text.md)
[**document_unlink** `POST /documents/{id}/unlink` Removes links of a document.](document_unlink.md)
[**document_generate** `POST /op/document.generate` Generates a document from a released template and files it at once as PDF/A, with its reference on the page, its type and the records it belongs to.](document_generate.md)
[**document_generate_many** `POST /op/document.generate_many` Generates up to 20 documents in one go, all or none, e.g. the lease of a flat and that of its parking space.](document_generate_many.md)
[**document_missing** `POST /op/document.missing` Lists the documents that records should have (document_target) and lack, that ended or end soon, or that were requested.](document_missing.md)
[**document_request** `POST /op/document.request` Asks a contact by e-mail for a missing document.](document_request.md)
[**document_template_search** `GET /document_templates` Searches document templates by filter, free text and sort.](document_template_search.md)
[**document_template_create** `POST /document_templates` Creates a document template.](document_template_create.md)
[**document_template_read** `GET /document_templates/{id}` Reads one document template by its id with all fields the API shows.](document_template_read.md)
[**document_template_update** `PATCH /document_templates/{id}` Changes fields of a document template.](document_template_update.md)
[**document_template_archive** `POST /document_templates/{id}/archive` Archives a document template.](document_template_archive.md)
[**document_template_delete_mistake** `POST /document_templates/{id}/delete_mistake` Deletes a document template captured by mistake, for good: only while it was never released.](document_template_delete_mistake.md)
[**document_template_new_version** `POST /document_templates/{id}/new_version` Starts the next version of a released template with the same text, as a draft; documents still come from the released one.](document_template_new_version.md)
[**document_template_preview** `POST /document_templates/{id}/preview` Fills the working text of a template, also a draft, or its released version with a record and returns the PDF.](document_template_preview.md)
[**document_template_release** `POST /document_templates/{id}/release` Releases the working text of a template: documents are made from it from now on.](document_template_release.md)
[**document_template_placeholders** `POST /op/document_template.placeholders` Lists the placeholders a template for a kind of record may use.](document_template_placeholders.md)
[**document_enclosure_search** `GET /document_enclosures` Searches document enclosures by filter, free text and sort.](document_enclosure_search.md)
[**document_enclosure_create** `POST /document_enclosures` Creates an enclosure.](document_enclosure_create.md)
[**document_enclosure_read** `GET /document_enclosures/{id}` Reads one enclosure by its id with all fields the API shows.](document_enclosure_read.md)
[**document_enclosure_update** `PATCH /document_enclosures/{id}` Changes fields of an enclosure.](document_enclosure_update.md)
[**document_enclosure_archive** `POST /document_enclosures/{id}/archive` Archives an enclosure.](document_enclosure_archive.md)
[**document_enclosure_delete_mistake** `POST /document_enclosures/{id}/delete_mistake` Deletes an enclosure captured by mistake, for good: only while no template has it.](document_enclosure_delete_mistake.md)
[**document_target_search** `GET /document_targets` Searches document targets by filter, free text and sort.](document_target_search.md)
[**document_target_create** `POST /document_targets` Creates a required document.](document_target_create.md)
[**document_target_read** `GET /document_targets/{id}` Reads one required document by its id with all fields the API shows.](document_target_read.md)
[**document_target_update** `PATCH /document_targets/{id}` Changes fields of a required document.](document_target_update.md)
[**document_target_archive** `POST /document_targets/{id}/archive` Archives a required document.](document_target_archive.md)
[**document_target_delete** `POST /document_targets/{id}/delete` Deletes a required document from the list, for good; documents that are there stay.](document_target_delete.md)
</div>
