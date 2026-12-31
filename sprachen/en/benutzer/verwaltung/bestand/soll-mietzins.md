---
description: "Enter and change the target rent of a unit in atrion and compare the rents of a property, also for many units at once."
---

# Target rent

The target rent says what a unit should cost per month: net rent and ancillary costs, from a given day. It applies whether or not the unit is let.

## Who can do this

People with the **atrion User** or **atrion Administrator** role. Only an **atrion Administrator** deletes a mistake.

## Steps

1. When you create a unit, enter the **Target net rent** and, if there are any, the **Ancillary costs on account** per month. Without a target net rent atrion does not save the unit. For units from the GWR atrion asks for the rents in a dialog.

2. Open the unit under **Management › Portfolio › Units** and choose the **Rent** tab. You see today's target rent with its components and, below, all earlier and future ones.

    ![Rent tab of a unit](../../../assets/screenshots/soll-mietzins/01-reiter.png)

3. Click **New target rent**, set **Valid from** and enter the amounts per month. Today's amounts are already filled in. With **Save** the previous target rent ends the day before.

    ![New target rent](../../../assets/screenshots/soll-mietzins/02-neuer-soll-mietzins.png)

4. **Management › Portfolio › Rents** shows all units with net rent, ancillary costs and gross rent, beside them the net rent of today's lease and the difference. To show the area and the net rent per m² and year, use the icon at the right of the list header. For one property only, use the **Target rents** button in the property. The **Without target rent** filter shows older units that still have none.

    ![List of rents](../../../assets/screenshots/soll-mietzins/03-mietzinse.png)

5. For several units select the rows and click **Enter target rents**. You fill in one line per unit; **Valid from** applies to all. All lines are saved or none; lines you do not change stay as they are.

    ![Enter target rents of several units](../../../assets/screenshots/soll-mietzins/04-mehrere-erfassen.png)

## Notes

- At most one target rent applies on any day. Earlier ones are kept.
- A unit always keeps a target rent: today's one ends only with the next one, and you correct the last one instead of deleting it.
- Units for own use and in a condominium need no target rent as long as nobody rents them. When you activate a lease there, atrion asks for it.
- A new lease takes over the target rent of the unit as a proposal. You can change it there; atrion shows a difference.
- The net rent of a target rent is above 0, also after a discount.
- When the property or the unit ends, atrion archives the target rents that would apply only afterwards.
- To change a wrong amount or day, use the icon **Correct** (pencil) in the row on the **Rent** tab and give the reason. The icon beside it, **End**, sets the last day. The name shows when you point at the icon. A discount is a positive amount and is subtracted.
- Without an area the price per m² stays empty.
- On the **Rent** tab you show the **Ancillary costs** with the icon at the right of the list header.
- You enter up to 500 units at a time. For Excel select the rows and then **Actions › Export**, see [Exporting](../../im-alltag/daten-austauschen/exportieren.md).
- Through the interface: `unit_create` with `target_rent`, `target_rent_create`, `target_rent_create_many`, `target_rent_end` and `target_rent_correct`.
