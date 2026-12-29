---
description: "Set up the atrion inbox: choose the AI provider for the recognition and set an e-mail address for post and scanner."
---

# Set up the inbox

The inbox works right away. With an AI provider atrion fills in the details itself, and with an e-mail address it also takes e-mails and scans.

## Who can do this

For the AI, people with the role **atrion Administrator**. For the e-mail address, people with administrator rights in Odoo (**Settings**).

## Steps

1. Open **AI › Uses** and choose **Recognise documents**. Choose the **Provider** and the **Model**. Only providers that may receive personal data are offered. **Calls per day** limits how often atrion asks it. If many poor scans or photos come in, also choose a provider with an OCR model for **Read scans and photos**; it then receives the file.

    ![The use Recognise documents](../../../assets/screenshots/eingang-einrichten/01-verwendung.png)

2. Open **Inbox › Configuration**. Enter a name under **Address**, for example `documents`. Under **Accept e-mails from** you decide who may write to it: **Everybody** or only **Known contacts**. **Own staff** is offered only when the Odoo app **Employees** is installed. Click **Save**.

    ![The e-mail address of the inbox](../../../assets/screenshots/eingang-einrichten/02-adresse.png)

3. Set up your scanner so that it sends to this address. Every attachment becomes a document of its own in the inbox.

## Notes

- Approve a provider for personal data only if you have a data processing agreement with it. More under [Data protection](atrion_inbox.md#data-protection).
- Without a provider atrion still reads the documents, and the search finds their text. It suggests mandate and property only if the text contains a reference of atrion, for example D-2026-0001. Without a provider it does not recognise document type, address, names and dates; you fill in these details yourself.
- If the provider cannot be reached, the documents wait and atrion tries again later. You can file them anyway.
- For e-mails to arrive, your hosting partner must connect the incoming mail of the domain with atrion.
- Give the people who handle the inbox the role **atrion Inbox: File**.
