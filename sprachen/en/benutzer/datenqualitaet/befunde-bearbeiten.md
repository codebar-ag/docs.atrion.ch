---
description: "In the Data Checks app, look at the findings of the checks, apply a proposal or dismiss a finding."
---

# Working on findings

See what the checks found and deal with each finding: correct the record, apply the proposal or dismiss the finding.

## Who can do this

People with the role **atrion User**. They see the findings of the mandates they may see and the findings without mandate, for example about a contact.

## Steps

1. Open **Data Checks › Findings**. The list shows the active findings, grouped by category. Expand a category.

    ![Open Data Checks › Findings and expand a category](../../assets/screenshots/befunde-bearbeiten/01-liste.png)

2. Click a finding. It shows the check, the problem, the record, the current value and, if there is one, the **Proposal**. **Go to record** opens the record so you can correct it. **Apply** puts the proposal in. If the finding does not apply, click **Dismiss**.

    ![A finding with Go to record, Apply and Dismiss](../../assets/screenshots/befunde-bearbeiten/02-befund.png)

## Notes

- The column **Next step** says what to do. **Can be applied**: atrion has exactly one safe proposal, **Apply** is enough. **Choice needed**: several matches are possible; **Choose** shows them with their match, and you pick the right one. **Complete by hand**: there is no proposal, you correct the record yourself. You can filter and group by it.
- If a later run no longer finds the problem, the finding is **Done**. If it comes back, the finding is active again.
- A dismissed finding stays dismissed as long as the check finds the same. If the facts change, it is active again; once the problem is corrected, it is **Done**. **Reactivate** brings it back.
- **Apply** is only there when the check has a proposal, for example the spelling of Swiss Post, a UID from ZEFIX or an EGID from the GWR. atrion applies it with the same function you would run by hand and records the change in the history.
- For an unknown street the finding names the closest ones of the postcode; if a street of the same name lies under another postcode of the same place, it comes first. For a deleted company it names the company that took it over, if ZEFIX knows one.
- You confirm accounts of the mandates with **Confirm accounts**, in the finding or at the top of the list for several ticked findings. The filter **Account not confirmed** shows them all, see [Confirming the bank accounts of the mandates](index.md#confirming-the-bank-accounts-of-the-mandates).
- To handle several findings at once, tick them in the list and click **Apply** or **Dismiss** at the top. atrion tells you how many it applied or dismissed; findings without a proposal stay open.
- In a finding, **Apply** is highlighted when there is a proposal, otherwise **Go to record**.
- The list opens with the filter **My mandates**: the findings of the mandates one of your teams looks after, directly or through the management unit, the findings of mandates without a team (their management unit has none either) and the findings without a mandate. Remove it with **×** to see all.
- The list also opens with the filter **Chosen mandates**: it shows the findings of the mandates chosen in the company switcher at the top right and the findings without a mandate. If only the management company or every entry is chosen there, the list opens without this filter and shows all findings. Without it you see the findings of all mandates you may see.
- The filters **Active**, **Dismissed** and **Done** and the categories narrow the list. Under **Group By** you find **Category**, **Check**, **Problem** and **Mandate**.
- The missing GWR ids of buildings and units appear here as findings of the check **Missing GWR ids**.
