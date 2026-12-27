---
description: "File documents in the atrion inbox: drag them in, check the suggestions, choose the party or unit and take a document back."
---

# File documents

Drag documents into the inbox. atrion reads them and shows where they belong. You choose what is still open.

## Who can do this

People with the role **atrion Inbox: File**. They file at the mandates they see.

## Steps

1. Open **Inbox** and drag the files onto **Drag documents here**. **To check** lists what is waiting for you. Choose a document: in the middle you see it with the marked passages, on the right the details. If several units fit, choose one with a click.

    ![A work report in the inbox with two possible units](../../../assets/screenshots/dokumente-ablegen/01-eingang.png)

2. You always confirm a party yourself. Compare the name in the document with the suggestion and click it.

    ![Confirm the party of a termination](../../../assets/screenshots/dokumente-ablegen/02-partei-bestaetigen.png)

3. When everything is there, it says **Ready to file**. Check the name and click **File document**. The document gets a reference and is in the **Documents** tab of the mandate, the property and the unit.

    ![A termination is ready to file](../../../assets/screenshots/dokumente-ablegen/03-bereit.png)

4. **Filed** shows the latest documents and whether atrion filed them (**Automatic**) or a person checked them (**Checked**). If something is in the wrong place, click **Take back**. The document is in the inbox again and keeps its reference.

    ![A document filed automatically](../../../assets/screenshots/dokumente-ablegen/04-abgelegt.png)

## Notes

- PDFs, scans and photos in German, French and Italian work best. You can file other files too; atrion does not read them.
- If a document concerns the whole property and not one unit, click the suggestion for it at the unit.
- If the document carries a reference of atrion, for example a signed contract, atrion offers **New version of**. The reference stays, and so do the earlier versions.
- If the same file arrives a second time, atrion points it out.
- **Discard document** is for advertising and misdirected post.
- Through the interface: `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` and `inbox_entry_take_back`.
