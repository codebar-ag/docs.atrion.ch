---
description: "What the lease of a unit in atrion names: name in the lease, ancillary rooms for sole use, rooms for shared use and a note."
---

# Unit for the lease

In the **Lease** tab of a unit you record what the lease names besides the unit itself: the cellar compartment, the laundry room, the bicycle cellar and whatever else belongs to it.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open the unit under **Management › Portfolio › Units** and choose the **Lease** tab. **Name in the lease** holds what the unit is called in the lease; left empty, the name of the unit applies.

    ![Lease tab of a unit](../../../assets/screenshots/objekt-mietvertrag/01-reiter.png)

2. Under **Ancillary rooms for sole use** click **Add a line** and choose the **Kind**, for example cellar compartment or attic compartment, then the **Number** of the room (for example K 05) and the **Area (m²)**. If the room is itself a unit of the property, choose it under **Unit of the room**.

    ![A cellar compartment as ancillary room](../../../assets/screenshots/objekt-mietvertrag/02-nebenraum.png)

3. Under **For shared use** tick what the tenants share with others: laundry room, drying room, bicycle cellar, garden, hobby room or roof terrace. Whatever else the lease names, for example a space on the forecourt, goes under **Note for the lease**. Save with **Save**.

    ![Shared use and note for the lease](../../../assets/screenshots/objekt-mietvertrag/03-mitbenuetzung.png)

## Notes

- The kinds of ancillary rooms and the rooms for shared use are fixed lists in all four languages, so the lease names them in the tenants' language.
- An ancillary room that is a unit itself must belong to the same property; a unit cannot be its own ancillary room.
- If ancillary rooms and shared use came as free text from an import, atrion turned them once into lines and ticks. Whatever it did not recognise is in the **Note for the lease**, word for word.
- Through the interface: `unit_update` with `lease_name`, `ancillary_rooms`, `shared_use` and `lease_note`.
