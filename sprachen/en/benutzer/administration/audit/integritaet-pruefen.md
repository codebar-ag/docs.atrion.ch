---
description: "Check the integrity of the atrion audit: view daily anchors and start a check of the hash chain and the timestamps."
---

# Checking integrity

Prove that the audit log has not been changed since it was recorded.

## Who can do this

People with the **Audit: Read** right. People with **Audit: Administrator** may start a check. The administration account has both rights from the start.

## Steps

1. Open **Audit › Integrity › Daily anchor**. For every day there is an anchor with the number of entries, the timestamp service and the status: **Confirmed** with a timestamp, **Open** as long as it is missing, **Error** when it is still missing 24 hours after the end of the day. atrion then tries again once a day. Without a timestamp service the anchor stays **Open**. The first anchor is created in the night after installation.

    ![Open Audit › Integrity › Daily anchor](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Open **Integrity › Check integrity**, choose the period and the tables and click **Start check**. The check runs in the background. You find the result under **Integrity › Checks**: **OK** or **Deviation**, with the details in the **Findings** tab. **Print check report** creates the report as PDF.

    ![Open Integrity › Check integrity, choose the period and the tables and click Start check](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251323?dnt=1&title=0&byline=0&portrait=0" title="Video: Checking integrity" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- atrion also checks the integrity automatically: every week the last days and a piece of the older ones, every month the whole previous month. This way every day is checked at least twice a year.
- Every entry is chained to the previous one, and every daily anchor to the anchor before it. If an entry is changed, removed or inserted later, the check reports a **Deviation**, and the log holds a critical event.
- There is an independent timestamp when a timestamp service is entered under [Configuring the audit](audit-einstellungen.md) and your hosting partner has stored its certificate on the server. Only a timestamp of this service counts, made at most 24 hours after the end of the day.
- The findings **Entries logged late** and **Request missing** are information. They do not count as deviations.
- A check with the status **Aborted** proves nothing. Start it again.
- As evidence towards third parties, your hosting partner can also check the log without Odoo, with the audit's program `verify_external.py`.
