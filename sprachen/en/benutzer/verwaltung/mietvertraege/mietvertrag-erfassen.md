---
description: "Record a lease with the assistant in atrion: units, tenant, terms, rent and deposit in one go, then activate it or save a draft."
---

# Record a lease

The assistant takes you through everything a lease needs, even when a parking space or a hobby room belongs to it.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Open **Management › Leases › Enter lease**, or click **Enter lease** on the unit. Choose the start of the lease and the unit. You choose parking spaces and ancillary rooms under **With these units**: each unit gets a lease of its own, linked with the main lease. **Next** takes you to the next step.

    ![Choose the units](../../../assets/screenshots/mietvertrag-erfassen/01-objekte.png)

2. Choose an **Existing party**, or record new tenants with **People or company**. From two people on, atrion creates the community with its members.

    ![Choose the tenant](../../../assets/screenshots/mietvertrag-erfassen/02-mietpartei.png)

3. Check the lease type, fixed term, minimum term, notice period and termination dates. atrion proposes them. Tick **Family home** if it is one.

    ![Check the terms](../../../assets/screenshots/mietvertrag-erfassen/03-konditionen.png)

4. Check the rent of each unit; atrion proposes the target rent. Name the ancillary costs one by one, on account or as a flat rate. **Last gross** shows the last rent for comparison.

    ![Rent and ancillary costs](../../../assets/screenshots/mietvertrag-erfassen/04-mietzins.png)

5. Enter the deposit if you have agreed one. The VAT option only appears if the property is opted.

    ![Enter the deposit](../../../assets/screenshots/mietvertrag-erfassen/05-kaution.png)

6. Check everything and click **Activate**, or **Save as draft** if something is still missing.

    ![Summary before activation](../../../assets/screenshots/mietvertrag-erfassen/06-zusammenfassung.png)

## Notes

- From the **Units** step on, the lease is saved as a draft. With **Close, keep the draft** you go on later: from the lease with **Continue in the assistant**, or from the unit with **Enter lease**. **Discard the draft** deletes it with everything you entered.
- An active lease without a rent counts as zero francs in the rent roll. The summary names such leases before you activate them.
- If something is missing on activation, atrion shows everything at once. Linked leases are activated together, all or none.
- On activation, the vacancy of the unit ends on the day before the lease starts. If the unit is already let, atrion names the existing lease.
- The number consists of the number of the unit and a running number: **12/101-3** is the third lease of unit 12/101. It is never given twice.
- From **Active** on, unit, lease type and start of the lease are locked. You change them with **Change master data** and state the reason.
- On activation the lease takes over the name, ancillary rooms and shared use [from the unit](../bestand/objekt-mietvertrag.md). Later changes to the unit do not change the lease, unless you click **Take over from the unit again**.
- After a sale of the property, the lease goes on with the new owner (art. 261 CO). The lease keeps the landlord of its start; below it stands **Landlord today** as soon as it is another one. [Documents](../dokumente/dokument-erzeugen.md) name the one of the day you create them.
- The tenant number from the previous system is under **Previous tenant number**; the search finds the lease by it.
- You discard a draft that you entered yourself in the assistant. Any other draft is removed by an atrion Administrator with **Delete mistake**.
- Through the interface: `lease_capture`, `lease_create`, `lease_update` and `lease_activate`.
