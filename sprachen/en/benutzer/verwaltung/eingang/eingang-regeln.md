---
description: "Rules for the atrion inbox: per document type file automatically or always check, and create tasks for a person."
---

# Rules for the inbox

For each document type you decide whether atrion files a clear document by itself and who gets a task afterwards.

## Who can do this

People who have both roles: **atrion Administrator** and **atrion Inbox: File**. With **atrion Inbox: File** alone you see the rules but cannot change them.

## Steps

1. Open **Inbox › Rules**. Every document type has a rule. At the start all of them say **Always check**. The list shows how many documents have been checked and for how many of them the suggestions were right.

    ![Rules per document type](../../../assets/screenshots/eingang-regeln/01-regeln.png)

2. Open a rule. Under **Filing** choose **File automatically** if atrion may file a document of this type by itself. Under **Task for** choose the person who gets a task after filing, and below it what is to be done.

    ![A rule with a task](../../../assets/screenshots/eingang-regeln/02-regel.png)

## Notes

- atrion files automatically only when everything is clear. Otherwise the document waits under **To check**.
- A document that only gives the name of a mandate is always checked by a person. It is filed automatically only if it also states the mandate number, an account, the UID or the email address of the owner, or atrion finds the property, for example by its address. A customer number alone is not enough. You therefore check management contracts and powers of attorney without a mandate number yourself.
- Document types with a party, such as terminations and rental contracts, are always checked by a person.
- Leave a document type on **Always check** for a while first and see how often the suggestions are right. Switch only when at most one document in a hundred was wrong.
- Your hosting partner can measure the recognition beforehand, with a test set of 162 invented documents and your AI provider.
- Only someone who sees the mandate of the document gets the task.
- Through the interface: `inbox_rule_search`, `inbox_rule_read` and `inbox_rule_update`.
