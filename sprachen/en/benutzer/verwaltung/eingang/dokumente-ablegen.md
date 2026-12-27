---
description: "File documents in the atrion inbox: upload them, check them in the list Process, recognise them again, file and take back."
---

# File documents

Upload documents in the **Inbox**. atrion reads them. **Process** shows what is ready and where something is missing.

## Who can do this

People with the role **atrion Inbox: File**. They file at the mandates they see.

## Steps

1. Open **Inbox** and click **Upload**. Drag the files onto **Drag documents here**, or click it and choose them. Once all of them are uploaded, the window closes and the documents are in the list **Process**.

    ![Upload documents in the inbox](../../../assets/screenshots/dokumente-ablegen/01-hochladen.png)

2. The list **Process** shows all documents that are not filed yet. The **Status** says how far they are. Select the documents with the status **Ready** with the boxes on the left and click **File**.

    ![The list Process with the status of each document](../../../assets/screenshots/dokumente-ablegen/02-verarbeiten.png)

3. If something is missing, click the document. On the left you see it with the marked passages, on the right the details. If several units fit, choose one with a click. You always confirm a party yourself: compare the name in the document with the suggestion and click it.

    ![Confirm the party of a termination](../../../assets/screenshots/dokumente-ablegen/03-partei-bestaetigen.png)

4. When everything is there, it says **Ready to file**. Check the name and click **File document**. The document gets a reference and is in the **Documents** tab of the mandate, the property and the unit.

    ![A termination is ready to file](../../../assets/screenshots/dokumente-ablegen/04-bereit.png)

5. If something is in the wrong place, remove the filter in the search, open the filed document and click **Take back**. It is under **Process** again and keeps its reference.

    ![A document filed automatically](../../../assets/screenshots/dokumente-ablegen/05-abgelegt.png)

## The status

| Status | What it means |
|---|---|
| **In progress** | atrion is still reading the document or waits for the AI provider. |
| **To check** | A detail is missing or in doubt. The list says which one. |
| **Ready** | Everything is there and clear. You can file it. |
| **Filed** | The document is at the mandate. |

## Notes

- atrion remembers the account and the customer number of the documents you file. It suggests the same mandate for the next document with the same number.
- If atrion read a document badly, click **Recognise again**, in the document or in the list for several at once. atrion then reads it more thoroughly. What you entered yourself stays.
- If you also select documents in the list that are not ready, atrion files only the others and names the rest with the reason.
- PDFs, scans and photos in German, French and Italian work best. You can file other files too; atrion does not read them.
- If a document concerns the whole property and not one unit, click the suggestion for it at the unit.
- If the document carries a reference of atrion, for example a signed contract, atrion offers **New version of**. The reference stays, and so do the earlier versions.
- If the same file arrives a second time, atrion points it out.
- **Discard document** is for advertising and misdirected post.
- Through the interface: `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` and `inbox_entry_take_back`.
