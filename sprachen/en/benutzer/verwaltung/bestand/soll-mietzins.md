---
description: "Enter and change the target rent of a unit in atrion and compare the rents of a property, also for many units at once."
---

# Target rent

The target rent says what a unit should cost per month: net rent and ancillary costs, from a given day. It applies whether or not the unit is let.

## Who can do this

People with the **atrion User** or **atrion Administrator** role. Only an **atrion Administrator** deletes a mistake.

## Steps

1. Open the unit under **Management › Portfolio › Units** and choose the **Rent** tab. You see today's target rent with its components and, below, all earlier and future ones.

    ![Rent tab of a unit](../../../assets/screenshots/soll-mietzins/01-reiter.png)

2. Click **New target rent**, set **Valid from** and enter the amounts per month. Today's amounts are already filled in. With **Save** the previous target rent ends the day before.

    ![New target rent](../../../assets/screenshots/soll-mietzins/02-neuer-soll-mietzins.png)

3. **Management › Portfolio › Target rents** shows all units with area, net rent, ancillary costs, gross rent and net rent per m² and year. For one property only, use the **Target rents** button in the property. The **Without target rent** filter shows what is still missing.

    ![List of rents](../../../assets/screenshots/soll-mietzins/03-mietzinse.png)

4. For several units select the rows and click **Enter target rents**. You fill in one line per unit; **Valid from** applies to all. All lines are saved or none; lines you do not change stay as they are.

    ![Enter target rents of several units](../../../assets/screenshots/soll-mietzins/04-mehrere-erfassen.png)

## Notes

- At most one target rent applies on any day. Earlier ones are kept.
- When the property or the unit ends, atrion archives the target rents that would apply only afterwards.
- To change a wrong amount or day, use the icon **Correct** (pencil) in the row on the **Rent** tab and give the reason. The icon beside it, **End**, sets the last day. The name shows when you point at the icon. A discount is a positive amount and is subtracted.
- Without an area the price per m² stays empty.
- On the **Rent** tab you show the **Ancillary costs** with the icon at the right of the list header.
- You enter up to 500 units at a time. For Excel select the rows and then **Actions › Export**, see [Exporting](../../im-alltag/daten-austauschen/exportieren.md).
- Through the interface: `target_rent_create`, `target_rent_create_many`, `target_rent_end` and `target_rent_correct`.
