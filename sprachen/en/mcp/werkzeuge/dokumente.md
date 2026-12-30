---
description: "atrion MCP tools for Documents and templates: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Documents and templates

File, find and download documents, generate them from templates and maintain the templates. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `document_add_signed` | writing | atrion User | Adds the scan of the signed document to a generated document, with the same reference. ([REST](../../api/referenz/dokumente/document_add_signed.md)) |
| `document_archive` | writing | atrion User | Archives a document. ([REST](../../api/referenz/dokumente/document_archive.md)) |
| `document_create` | writing | atrion User | Creates a document. ([REST](../../api/referenz/dokumente/document_create.md)) |
| `document_download` | reading | atrion User | Returns the file of a document, the current version or the one atrion generated, in base64. ([REST](../../api/referenz/dokumente/document_download.md)) |
| `document_generate` | writing | atrion User | Generates a document from a released template and files it at once as PDF/A, with its reference on the page, its type and the records it belongs to. ([REST](../../api/referenz/dokumente/document_generate.md)) |
| `document_generate_many` | writing | atrion User | Generates up to 20 documents in one go, all or none, e.g. the lease of a flat and that of its parking space. ([REST](../../api/referenz/dokumente/document_generate_many.md)) |
| `document_link` | writing | atrion User | Links a document to further records of its mandate, e.g. the house rules of a property to a unit. ([REST](../../api/referenz/dokumente/document_link.md)) |
| `document_missing` | reading | atrion User | Lists the documents that records should have (document_target) and lack, that ended or end soon, or that were requested. ([REST](../../api/referenz/dokumente/document_missing.md)) |
| `document_read` | reading | atrion User | Reads one document by its id with all fields the API shows. ([REST](../../api/referenz/dokumente/document_read.md)) |
| `document_read_again` | writing | atrion User | Reads the text of a document anew, within minutes in the background, e.g. after the AI provider for scans was down or the recognition of scans was switched on. ([REST](../../api/referenz/dokumente/document_read_again.md)) |
| `document_request` | writing | atrion User | Asks a contact by e-mail for a missing document. ([REST](../../api/referenz/dokumente/document_request.md)) |
| `document_search` | reading | atrion User | Searches documents by filter, free text and sort. ([REST](../../api/referenz/dokumente/document_search.md)) |
| `document_text` | reading | atrion User | Reads the text of a document, e.g. of a PDF, in parts of 8000 characters. ([REST](../../api/referenz/dokumente/document_text.md)) |
| `document_unlink` | writing | atrion User | Removes links of a document. ([REST](../../api/referenz/dokumente/document_unlink.md)) |
| `document_update` | writing | atrion User | Changes fields of a document. ([REST](../../api/referenz/dokumente/document_update.md)) |
| `document_template_archive` | writing | atrion Administrator | Archives a document template. ([REST](../../api/referenz/dokumente/document_template_archive.md)) |
| `document_template_create` | writing | atrion User | Creates a document template. ([REST](../../api/referenz/dokumente/document_template_create.md)) |
| `document_template_delete_mistake` | writing | atrion Administrator | Deletes a document template captured by mistake, for good: only while it was never released. ([REST](../../api/referenz/dokumente/document_template_delete_mistake.md)) |
| `document_template_new_version` | writing | atrion User | Starts the next version of a released template with the same text, as a draft; documents still come from the released one. ([REST](../../api/referenz/dokumente/document_template_new_version.md)) |
| `document_template_placeholders` | reading | atrion User | Lists the placeholders a template for a kind of record may use. ([REST](../../api/referenz/dokumente/document_template_placeholders.md)) |
| `document_template_preview` | reading | atrion User | Fills the working text of a template, also a draft, or its released version with a record and returns the PDF. ([REST](../../api/referenz/dokumente/document_template_preview.md)) |
| `document_template_read` | reading | atrion User | Reads one document template by its id with all fields the API shows. ([REST](../../api/referenz/dokumente/document_template_read.md)) |
| `document_template_release` | writing | atrion Administrator | Releases the working text of a template: documents are made from it from now on. ([REST](../../api/referenz/dokumente/document_template_release.md)) |
| `document_template_search` | reading | atrion User | Searches document templates by filter, free text and sort. ([REST](../../api/referenz/dokumente/document_template_search.md)) |
| `document_template_update` | writing | atrion User | Changes fields of a document template. ([REST](../../api/referenz/dokumente/document_template_update.md)) |
| `document_enclosure_archive` | writing | atrion Administrator | Archives an enclosure. ([REST](../../api/referenz/dokumente/document_enclosure_archive.md)) |
| `document_enclosure_create` | writing | atrion User | Creates an enclosure. ([REST](../../api/referenz/dokumente/document_enclosure_create.md)) |
| `document_enclosure_delete_mistake` | writing | atrion Administrator | Deletes an enclosure captured by mistake, for good: only while no template has it. ([REST](../../api/referenz/dokumente/document_enclosure_delete_mistake.md)) |
| `document_enclosure_read` | reading | atrion User | Reads one enclosure by its id with all fields the API shows. ([REST](../../api/referenz/dokumente/document_enclosure_read.md)) |
| `document_enclosure_search` | reading | atrion User | Searches document enclosures by filter, free text and sort. ([REST](../../api/referenz/dokumente/document_enclosure_search.md)) |
| `document_enclosure_update` | writing | atrion User | Changes fields of an enclosure. ([REST](../../api/referenz/dokumente/document_enclosure_update.md)) |
| `document_target_archive` | writing | atrion Administrator | Archives a required document. ([REST](../../api/referenz/dokumente/document_target_archive.md)) |
| `document_target_create` | writing | atrion Administrator | Creates a required document. ([REST](../../api/referenz/dokumente/document_target_create.md)) |
| `document_target_delete` | writing | atrion Administrator | Deletes a required document from the list, for good; documents that are there stay. ([REST](../../api/referenz/dokumente/document_target_delete.md)) |
| `document_target_read` | reading | atrion User | Reads one required document by its id with all fields the API shows. ([REST](../../api/referenz/dokumente/document_target_read.md)) |
| `document_target_search` | reading | atrion User | Searches document targets by filter, free text and sort. ([REST](../../api/referenz/dokumente/document_target_search.md)) |
| `document_target_update` | writing | atrion Administrator | Changes fields of a required document. ([REST](../../api/referenz/dokumente/document_target_update.md)) |
