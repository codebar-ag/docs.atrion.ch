---
description: "External numbers of a unit in atrion: numbers of the meter reading company, for electricity, gas, water and the fibre outlet (OTO), with provider and validity."
---

# External numbers of a unit

Under **External numbers** in the **Keys and numbers** tab of a unit you keep the numbers others give the unit, for example the meter reading company, the electricity utility or the fibre outlet (OTO-ID).

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open the unit under **Management › Portfolio › Units** and choose the **Keys and numbers** tab. The **External numbers** are at the bottom.

    ![External numbers of a unit](../../../assets/screenshots/externe-nummern/01-reiter.png)

2. Click **Add a line**. Under **Provider of the number** choose who gave the number, then the **Kind** (meter reading, electricity, gas, water or fibre (OTO)), enter the **Number** and the date **From**. Save with **Save**.

    ![A new external number](../../../assets/screenshots/externe-nummern/02-zeile.png)

## Notes

- A new number of the same kind ends the previous one the day before, for example when the meter reading company changes. The old number stays in the list in grey, so the history is kept.
- The **Provider of the number** is a party, for example the meter reading company as a company in the contacts.
- **Until** cannot be before **From**. While **Until** is empty, the number is valid.
- Through the interface: `unit_update` with `external_numbers`. Entries with `id` change a number, entries without `id` are added; the interface deletes no number.
