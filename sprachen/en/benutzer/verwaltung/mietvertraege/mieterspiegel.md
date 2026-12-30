---
description: "Rent roll in atrion: all units of a property or mandate with tenant, rent and vacancy on a key date."
---

# Rent roll

The rent roll shows who rents what on a key date, what it costs and what is vacant.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Open **Management › Leases › Rent roll**. Every unit is listed once, with tenant, net rent, ancillary costs and gross rent. With the icon at the right of the list header you show the **Vacancy reason**: vacant units have it when it says more than "Vacant", for example "Renovation".

    ![Rent roll of a property](../../../assets/screenshots/mieterspiegel/01-liste.png)

2. With **Key date** you choose another day, also in the past or the future, and if you like a mandate or a property.

    ![Choose the key date of the rent roll](../../../assets/screenshots/mieterspiegel/02-stichtag.png)

3. On the mandate and the property, **Contract rent per month** shows the total of today. A click opens the rent roll for it.

    ![Contract rent on the property](../../../assets/screenshots/mieterspiegel/03-vertragsmietzins.png)

## Notes

- A unit its owner lives in shows **Lived in by the owner** and does not count as vacant. The same goes for **Own use**: the owner uses the unit without living there. A filter of the same name finds each of them.
- If you give up the management of a property, the unit stays let until the last day, without notice given. After that it does not count as vacant, because you no longer manage it.
- Use the icon at the right of the list header to show the area, the difference to the [target rent](../bestand/soll-mietzins.md), the price per m² and year and the reference interest rate. The filter **Below the target rent** shows where you charge less.
- For Excel, select the rows and then **Actions › Export**.
- With `lease_rent_roll`, an AI assistant answers questions such as “Who lives in 12/101, and since when?”.
