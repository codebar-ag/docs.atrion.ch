---
description: "Check the integrity of the atrion audit: view daily anchors and start a check of the hash chain and the timestamps."
---

# Checking integrity

Prove that the audit log has not been changed since it was recorded.

## Who can do this

People with the **Audit: Read** right. People with **Audit: Administrator** may start a check. The administration account has both rights from the start.

## Steps

1. Open **Administration › Monitoring › Audit › Integrity › Daily anchor**. For every day there is an anchor with the number of entries, the timestamp service and the status. The first anchor is created in the night after installation.

    ![Open Administration › Monitoring › Audit › Integrity › Daily anchor](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Open **Integrity › Check integrity**, choose the period and the tables and click **Start check**. You find the result under **Integrity › Checks**, with a check report as PDF.

    ![Open Integrity › Check integrity, choose the period and the tables and click Start check](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

## Notes

- atrion also checks the integrity automatically, weekly and monthly.
- Every entry is chained to the previous one, and every day is anchored with an independent timestamp. A later change would turn the check red.
