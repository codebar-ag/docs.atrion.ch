---
description: "Enter opening balances in atrion: what tenants and owners owe or have paid too much on the key date, and how to correct them."
---

# Opening balances

You take over the open amounts of the tenants and owners of a mandate from the books kept before.

!!! note "atrion does not charge rents yet"

    The balances stay as you took them over until somebody books on them. An opening balance therefore shows the state on the key date, not the one of today.

## Who can do this

People with the **Bookkeeper** right in accounting, for the mandates they see.

## Steps

1. Open **Accounting › Transactions › Opening balances**. For each mandate the list shows the entry with its date and, if it is reversed, by what. Click **Enter opening balances**.

    ![List of the opening balances](../../../assets/screenshots/eroeffnungssaldi/01-liste.png)

2. Choose the mandate and the **Key date**: the balances hold at the end of that day. Enter one line per account with contact, property and **Balance**. If the balance belongs to exactly one lease or exactly one unit ownership, choose it too. **Account before** holds the number from the books kept before.

    ![Enter opening balances](../../../assets/screenshots/eroeffnungssaldi/02-erfassen.png)

3. Compare the total below the list with the books kept before and click **Enter opening balances**. atrion posts all lines in one entry and opens it.

    ![Entry with the opening balances](../../../assets/screenshots/eroeffnungssaldi/03-buchung.png)

## Correct wrong balances

You do not change posted opening balances. You reverse them and enter them again.

1. Open the entry, click **Reverse opening balances** and give the reason. Both entries stay. Whatever was already settled with the balances is open again.

    ![Reverse opening balances](../../../assets/screenshots/eroeffnungssaldi/04-stornieren.png)

2. Click **Enter opening balances** in the list and choose the mandate: the previous lines are there again. Correct what was wrong and enter them.

## Notes

- A positive balance means that the contact owes the amount. A negative one means that they have paid too much. Zero is not possible.
- All balances are on account **1100**, credits too. The counter entry is on the account for undistributed profits.
- Every mandate has at most one valid set of opening balances. If there already is one, atrion names its entry.
- The property belongs to the mandate. The contact is or was a tenant of the chosen lease or an owner of the chosen unit.
- If the books of the mandate are already closed on the key date, atrion refuses. A reversal never lies before the day of the entry.
- If something is wrong, atrion names the errors together and posts nothing.
- Through the interface: `opening_balance_create`, on request with a control total (`total`) and as a check only (`dry_run`), and `opening_balance_reverse`.
