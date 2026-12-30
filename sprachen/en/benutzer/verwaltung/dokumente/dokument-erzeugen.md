---
description: "Generate a document in atrion: choose a template, check the PDF with letterhead, file it with a reference and add the signed version later."
---

# Generate a document

atrion fills a template with the data of the record and files the PDF with the letterhead of the management unit.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Click **Generate** in the **Documents** tab and choose the **Template**. For a party you also choose the mandate whose letterhead applies.

    ![Choose the template](../../../assets/screenshots/dokument-erzeugen/01-vorlage.png)

2. **Preview** shows the finished PDF. If a value is missing, it is listed above the preview; without it no document is made.

    ![Preview of the document](../../../assets/screenshots/dokument-erzeugen/02-vorschau.png)

3. **Generate and file** files the PDF. The reference is on the page too. When the document comes back signed, add the scan with **Add signed version**.

    ![The filed document](../../../assets/screenshots/dokument-erzeugen/03-abgelegt.png)

## Notes

- A generated document never changes, even if you change the template or the data later.
- You can choose released templates only (see [Document templates](dokumentvorlagen.md)).
- A letter goes to the correspondence address of the party, otherwise to its main address. If a representative receives the post, the address window shows «c/o».
- As landlord, the document names whoever owns the property on the **Date** of the document, not the owner at the start of the lease. After a sale, a letter about the same lease therefore names the new owner, from their first day on. The preview shows the same.
- The PDFs are in the archive format PDF/A.
- Through the interface: `document_generate` and `document_add_signed`.
