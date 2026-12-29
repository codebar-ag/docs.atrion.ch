---
description: "Find missing documents in atrion: what is missing or ends at properties, mandates and units, and request it by e-mail."
---

# Missing documents

atrion shows which documents are missing, have expired or end soon. You request them with a few clicks.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see. **atrion Administrator** decides which documents are required.

## Steps

1. Open **Management › Portfolio › Missing documents**. The list shows for each mandate, property and unit what is missing or ends. The **Overview** also counts the open documents of each mandate.

    ![List of missing documents](../../../assets/screenshots/fehlende-dokumente/01-liste.png)

2. On the record itself they are at the top of the **Documents** tab. Click **Request**.

    ![Missing documents in the tab](../../../assets/screenshots/fehlende-dokumente/02-reiter.png)

3. Choose the contact under **Request from**, check the deadline under **Deadline in** and click **Request**. The contact gets an e-mail with a link and uploads the document there. atrion files it in the right place.

    ![Request a document](../../../assets/screenshots/fehlende-dokumente/03-anfordern.png)

4. You decide which documents are required under **Master data › Portfolio › Required documents**. **Notice (days)** sets how early atrion warns before the end.

    ![Required documents](../../../assets/screenshots/fehlende-dokumente/04-benoetigte-dokumente.png)

## Notes

- The list opens with the filter **Chosen mandates** and shows the mandates chosen in the company switcher at the top right; with none chosen, all.
- At the start every property needs an insurance policy and a land register extract.
- When the deadline has passed, atrion reminds the contact once.
- The page behind the link names the management unit that asks and the document it needs. The contact can upload several files through the same link, for example each page on its own. atrion files all of them at the record you asked for; only people who see the mandate see them. The contact cannot choose another record.

    ![Page behind the link in the e-mail](../../../assets/screenshots/fehlende-dokumente/05-hochladen.png)

    ![Confirmation after the upload](../../../assets/screenshots/fehlende-dokumente/06-hochgeladen.png)

- When a document ends, one person from the teams of the mandate or its management unit gets a task: first the clerk, then the responsible person, then the other members.
- Through the interface: `document_missing` and `document_request`.
