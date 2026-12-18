---
description: "The portfolio in atrion: the properties of a mandate with number, address, type, EGRID, VAT option and values."
---

# Portfolio

In the menu **Portfolio › Real estate** you keep the properties of your mandates. A property belongs to exactly one mandate; you see only the properties of the mandates you chose in the company switcher at the top right.

A property has:

- the **number**: atrion proposes the next free number (from 1, the start value can be changed under **Settings › atrion › Portfolio**), you can overwrite it; each number exists only once,
- the **name**: if you leave it empty, atrion uses street and house number,
- the **address**: street, house number, postcode and city; atrion adds municipality and canton from the locality register,
- the **type** (residential, commercial, mixed, parking, building land) and the **EGRID** from the land register (CH and 12 digits),
- the **analytic account**: atrion creates it with the property in the plan «Real estate» of the mandate company (code = number, name = number and name) and keeps number and name up to date; once it has bookings, the property stays in its mandate,
- the **VAT option** with start and end, and the **market value** and **tax value**.

A new property is in the status **Draft**. Status, archiving and end change only through the buttons, never directly in the field. A property is not deleted, it is archived.

The interface offers the same functions: REST at `/api/atrion/v1/properties` and the MCP tools `property_search`, `property_read`, `property_create` and `property_update`.
