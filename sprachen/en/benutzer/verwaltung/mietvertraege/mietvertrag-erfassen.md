---
description: "Record a lease in atrion: unit, tenant and terms, link the parking space and activate both."
---

# Record a lease

You choose the unit, the tenant and the start of the lease; atrion proposes the lease type, notice period and termination dates.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Open **Management › Leases › Leases** and click **New**. Choose the **Unit**, the **Tenant** and the **Start of the lease**. For a fixed term, set **Fixed term until**. Save with **Save**: the lease now has a number and is a draft.

    ![Lease in draft](../../../assets/screenshots/mietvertrag-erfassen/01-entwurf.png)

2. In the **Terms** tab, check the notice period, the termination dates and the minimum term. Tick **Family home** if it is one.

    ![Terms of a lease](../../../assets/screenshots/mietvertrag-erfassen/02-konditionen.png)

3. If a parking space or hobby room goes with it, record a lease of its own and choose the lease of the flat under **Main lease** in the **Unit** tab.

    ![Lease of a parking space with its main lease](../../../assets/screenshots/mietvertrag-erfassen/03-verknuepft.png)

4. Open the lease of the flat and click **Activate**. Linked leases are activated with it, all or none.

    ![Active lease with a linked parking space](../../../assets/screenshots/mietvertrag-erfassen/04-aktiv.png)

## Notes

- If something is missing on activation, atrion shows everything at once.
- On activation, the vacancy of the unit ends on the day before the lease starts. If the unit is already let, atrion names the existing lease.
- The number consists of the number of the unit and a running number: **12/101-3** is the third lease of unit 12/101. It is never given twice.
- From **Active** on, unit, lease type and start of the lease are locked. You change them with **Change master data** and state the reason.
- On activation the lease takes over the name, ancillary rooms and shared use [from the unit](../bestand/objekt-mietvertrag.md). Later changes to the unit do not change the lease, unless you click **Take over from the unit again**.
- The tenant number from the previous system is under **Previous tenant number**; the search finds the lease by it.
- An atrion Administrator removes a draft recorded by mistake with **Delete mistake**.
- Through the interface: `lease_create`, `lease_update` and `lease_activate`.
