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
| `document_link` | writing | atrion User | Links a document to further records of its mandate, e.g. ([REST](../../api/referenz/dokumente/document_link.md)) |
| `document_read` | reading | atrion User | Reads one document by its id with all fields the API shows. ([REST](../../api/referenz/dokumente/document_read.md)) |
| `document_search` | reading | atrion User | Searches documents by filter, free text and sort. ([REST](../../api/referenz/dokumente/document_search.md)) |
| `document_unlink` | writing | atrion User | Removes links of a document. ([REST](../../api/referenz/dokumente/document_unlink.md)) |
| `document_update` | writing | atrion User | Changes fields of a document. ([REST](../../api/referenz/dokumente/document_update.md)) |
| `document_template_archive` | writing | atrion Administrator | Archives a document template. ([REST](../../api/referenz/dokumente/document_template_archive.md)) |
| `document_template_create` | writing | atrion User | Creates a document template. ([REST](../../api/referenz/dokumente/document_template_create.md)) |
| `document_template_placeholders` | reading | atrion User | Lists the placeholders a template for a kind of record may use. ([REST](../../api/referenz/dokumente/document_template_placeholders.md)) |
| `document_template_preview` | reading | atrion User | Fills the working text of a template, also a draft, or its released version with a record and returns the PDF. ([REST](../../api/referenz/dokumente/document_template_preview.md)) |
| `document_template_read` | reading | atrion User | Reads one document template by its id with all fields the API shows. ([REST](../../api/referenz/dokumente/document_template_read.md)) |
| `document_template_release` | writing | atrion Administrator | Releases the working text of a template: documents are made from it from now on. ([REST](../../api/referenz/dokumente/document_template_release.md)) |
| `document_template_search` | reading | atrion User | Searches document templates by filter, free text and sort. ([REST](../../api/referenz/dokumente/document_template_search.md)) |
| `document_template_update` | writing | atrion User | Changes fields of a document template. ([REST](../../api/referenz/dokumente/document_template_update.md)) |
