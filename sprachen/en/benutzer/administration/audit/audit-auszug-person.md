---
description: "Create an audit extract for a person from atrion, as PDF or CSV, for example for a data subject access request."
---

# Audit extract for a person

Output everything a person did or that was stored about them as PDF or CSV, for example for a data subject access request.

## Who can do this

People with the **Audit: Read** right. The administration account has it from the start.

## Steps

1. Open **Audit › Reports › Audit extract person**. Choose whether you evaluate a person with a login (**User**) or a contact (**Partner**), the period, the **Contents** (changes, events, requests, viewed) and the **Format**. Enter a **Reason**, for example an access request under Art. 25 of the Swiss Data Protection Act, and click **Create**.

    ![Open Audit › Reports › Audit extract person](../../../assets/screenshots/audit-auszug-person/01-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251299?dnt=1&title=0&byline=0&portrait=0" title="Video: Audit extract for a person" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Every extract created is itself logged in the audit, with its reason.
- A PDF holds 10,000 entries at most. If there are more, atrion does not create it and tells you: choose CSV or a shorter period. CSV has no limit.
- Under **Reports › Anchor list** you find the daily anchors as evidence for auditors.
