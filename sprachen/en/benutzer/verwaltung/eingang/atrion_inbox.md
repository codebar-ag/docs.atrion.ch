---
modul: atrion_inbox
version: 20.0.1.0.0
quelle: 4373e9af
description: "atrion Inbox: read incoming documents, recognise them and file them at the right mandate, with clear rules for data protection."
---

# Inbox app

Incoming documents in one place: atrion reads them, recognises what they are about and files them where you work.

## Purpose

Terminations, policies, invoices and work reports arrive in many ways. They wait in the inbox until it is clear which mandate, property and unit they belong to. atrion reads the text, recognises the details with an AI provider, compares them with your master data and sets only what fits exactly once. You decide everything else. A party, such as the tenant of a termination, is always confirmed by a person.

## Installation

The app is part of every atrion installation, you do not install it separately. It builds on the apps [Documents](../dokumente/atrion_documents.md) and [AI](../../administration/ki/atrion_ai.md). For scans and photos the server needs the programs Tesseract and Poppler; your hosting partner sets them up, and the pre-check shows whether they are there.

## Features

| Feature | Where |
|---|---|
| [File documents](dokumente-ablegen.md) | **Inbox › Process** |
| [Rules for the inbox](eingang-regeln.md) | **Inbox › Rules** |
| [Set up the inbox](eingang-einrichten.md) | **Inbox › Configuration** and **AI › Uses** |

Under **Inbox › Process** you see what is still open. Remove the filter **Not filed yet** in the search to find everything that ever came in, filed documents included. Connected programs and AI assistants work with the same inbox and the same rights through the [atrion API](../../../api/index.md) and [MCP](../../../mcp/index.md).

## How atrion recognises the mandate

| In the document | atrion finds |
|---|---|
| Address, number of the property or EGID | the property and its mandate |
| Number of the mandate, alone, after the word mandate or beside the name of that mandate | the mandate |
| IBAN, account number, UID or email address of the owner | the mandate, if this is entered at the contact |
| Name of the owner, also in another order | the mandate; a person checks it |
| Account or customer number from an earlier document | the mandate at which you filed the earlier document |

If a number leads to several mandates, it no longer says anything and you choose yourself. atrion does not take another number in the text, for example a postcode, for the number of a mandate. If number and name lead to different mandates, a person decides.

## Settings

| Setting | Where | At the start |
|---|---|---|
| Provider, model and calls per day | **AI › Uses**, **Recognise documents** | no provider: you fill in the details yourself |
| Read scans and photos | **AI › Uses**, **Read scans and photos** | no provider: atrion reads them on your server |
| Address for e-mails and scanner | **Inbox › Configuration** | empty: no e-mails arrive |
| File automatically, task for a person | **Inbox › Rules** | **Always check**, no task |

## Access rights

| Task | atrion Inbox: File | atrion Administrator |
|---|---|---|
| See the inbox, file, take back and discard documents | yes | only with the role **atrion Inbox: File** |
| See the rules | yes | only with the role **atrion Inbox: File** |
| Change the rules | no | only with the role **atrion Inbox: File** |

A document in the inbox does not belong to any mandate yet. That is why only people with the role **atrion Inbox: File** see it, also in the **Documents** app and in the search. These people see every document in the inbox; give the role only to those who may handle the post of the whole organisation. Once filed, the rights of the mandate apply: whoever sees the mandate sees the document, nobody else does.

## Data protection

Incoming documents contain personal data. This is how atrion handles it:

- **Reading on your own server.** Text recognition and the comparison with the master data run on your server. Nothing leaves atrion. Only if you choose a provider for **Read scans and photos** does it read the scans and photos.
- **AI only with your approval.** atrion asks an AI provider only once you choose it for **Recognise documents** under **AI › Uses** and it is approved for personal data. A provider you only need for other uses receives no documents. Approve a provider only if you have a data processing agreement with it.
- **What the provider receives.** The text of the document and the list of document types. atrion does not send your master data. Only the provider you chose for **Read scans and photos** receives the file itself.
- **What atrion records.** The **Token usage** shows the time, model, number of tokens and duration of every call. atrion does not store the question and the answer there.
- **What atrion remembers.** For every document in the inbox, atrion stores the account and the customer number stated in it. With them it finds the mandate of later documents.
- **Discarded documents.** A discarded document is in the trash of the **Documents** app and is deleted there after the period you set.

A text in a document cannot give atrion orders: the AI only reads and carries out nothing. Only what stands word for word in the document is taken over.
