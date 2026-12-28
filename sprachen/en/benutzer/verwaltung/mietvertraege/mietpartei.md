---
description: "Tenant in atrion: couple, flat share or company as one party, joint liability, guarantee and change of tenant."
---

# Tenant and guarantee

On every day a lease has exactly one tenant party: a person, a company or a community such as a couple or a flat share.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Open the lease and the **Tenant** tab. You see the members, all tenants so far and where letters and invoices go.

    ![Tenant tab with members](../../../assets/screenshots/mietpartei/01-reiter.png)

2. If another party takes over the lease, for example one person after a separation, click **Change tenant**. Choose the new tenant, the date and the reason. The former tenant ends on the day before.

    ![Change the tenant](../../../assets/screenshots/mietpartei/02-wechsel.png)

3. Click **Add guarantee** and choose who guarantees, plus the amount and the validity.

    ![Add a guarantee](../../../assets/screenshots/mietpartei/03-buergschaft.png)

## Notes

- If someone moves into or out of a flat share, change the members of the [party](../kontakte-und-parteien/parteien.md) with the date. The lease stays the same.
- Members of a community are jointly liable. If something else was agreed, untick **Joint liability** in the draft.
- Whoever is liable as a tenant cannot also guarantee.
- **End** ends a guarantee on a day with the reason, for example because the lessor releases it; it stays in the history. You correct amount, dates or reason with **Correct** and a note.
- If the tenant of the main lease changes, the linked leases go along. If you remove one from the list, it keeps its tenant and is no longer linked.
- Letters and invoices go to the address of the tenant. Under **Letters to** and **Invoices to** you choose the unit or a contact instead.
- Through the interface: `lease_change_tenant`, `lease_guarantee_create` and `lease_guarantee_end`.
