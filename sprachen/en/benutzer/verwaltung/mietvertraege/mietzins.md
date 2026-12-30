---
description: "Keep the rent of a lease in atrion: net rent, ancillary costs one by one, due months and stepped rent, today and in advance."
---

# Rent

atrion knows for every day which rent applies and what it consists of.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Open the lease and the **Rent** tab. You see all past, current and future rents with net rent, gross rent and status.

    ![Rent tab of the lease](../../../assets/screenshots/mietzins/01-reiter.png)

2. Click **New rent**, check **Valid from** (the first of next month is proposed) and enter the amounts per month. Below, name every item of the ancillary costs one by one, for example heating, hot water or caretaking, each **On account** or **Flat rate**. The previous rent ends on the day before.

    ![New rent with ancillary costs](../../../assets/screenshots/mietzins/02-neuer-mietzins.png)

3. Check the rent and click the check mark **Set as definitive** in the row.

    ![Definitive rent](../../../assets/screenshots/mietzins/03-definitiv.png)

## Notes

- All rents of your mandates are under **Management › Leases › Rents of the leases**, on request only the provisional ones.
- A rent can only become definitive once every item of the ancillary costs is named one by one. What the lease does not name individually may not be charged separately.
- If the lease has a single flat rate for everything without listing the costs, choose the item **All ancillary costs**, always as **Flat rate**. No second flat rate stands beside it; this way such a rent can become definitive too.
- If the lease gives an amount of its own for each flat rate, enter it under **Amount per month** at the item: for all flat rates or for none. Together the amounts make up the flat rate of the rent, otherwise atrion refuses.
- A new rent takes over the flat rates of the one before. If their sum stays the same, the amounts of the single items stay too. If the sum differs, atrion only takes over the names, and you enter the amounts again if the lease gives them. If the new rent has no flat rate, they go. The same holds for `rent_create`.
- **Waste** and **Sewage** are two items. If the lease names both, choose both.
- A **Personal discount** is agreed with this tenant only. You enter it as a component of the rent of its own, without an end. It lowers the net rent; the **Net rent before the personal discount** stands beside it. If [another tenant](mietpartei.md) takes over the lease, it ends by itself on the day before, also in the rents you have recorded in advance. The target rent of the unit has none.
- You correct a rent with the pencil **Correct** in the row and a note that says why. The note is always required, for a provisional rent and through the interface (`note`) too.
- Use the icon at the right of the list header to show the end, the ancillary costs, the due dates and the difference from the target rent.
- You record future rents in advance, for example for a stepped rent. It is only valid if the lease runs for at least three years and the rent rises at most once a year (art. 269c CO). atrion warns you if one of these is missing.
- Recording an increase in atrion does not replace the official form.
- If the rent differs from the [target rent](../bestand/soll-mietzins.md) of the unit, atrion shows the difference.
- Through the interface: `rent_create`, `rent_set_definitive` and `rent_correct`.
