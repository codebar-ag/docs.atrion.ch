---
description: "The portfolio in atrion: the properties of a mandate with number, address, type, EGRID, VAT option and values."
---

# Portfolio

In the menu **Portfolio › Real estate** you keep the properties of your mandates. You show properties, buildings and units as a list or as cards; on a phone they open as cards with number, name, address and the key figures. A property belongs to exactly one mandate. Which mandates you may see is decided by your rights alone, for example the management units you are entered in (see [Who sees what](../../administration/berechtigungen/wer-sieht-was.md)).

The company switcher at the top right only sets a search filter in the lists. If you choose a mandate there (it shows as «number · name»), the lists under **Portfolio** open with the filter **Chosen mandates** and show only this mandate, its properties, buildings, units and ownership; a new property belongs to that mandate by default. A click on the name chooses only this mandate; you choose several with the checkboxes and **Confirm**. If you remove the filter in the search with **×**, you see everything from all mandates you may see. If no mandate is chosen at the top right but only the management company, or all entries are ticked, the lists show everything, and for a new property you choose among all your mandates. In the mandate, the buttons **Real estate**, **Units** and **Vacant units** lead straight to the portfolio. The interface has no company switcher; filter with `mandate` there.

A property has:

- the **number**: atrion proposes the next free number (from 1, the start value can be changed under **Management › Settings**), you can overwrite it; each number exists only once,
- the **name**: if you leave it empty, atrion uses street and house number,
- the **address**: street, house number with suffix (for example 12a), postcode and city; as soon as you type the postcode, atrion proposes city and canton as on a contact, and adds the municipality from the locality register,
- the **type** (residential, commercial, mixed, parking, building land) and the **EGRID** from the land register (CH and 12 digits),
- the **analytic account**: atrion creates it with the property in the plan «Real estate» of the mandate company (code = number, name = number and name) and keeps number and name up to date; once it has bookings, the property stays in its mandate,
- the **VAT option** with start and end, and the **market value** and **tax value**.

## Buildings

Every property has at least one building. The first one comes with the property and takes its address; add more in the tab **Buildings** of the property or under **Portfolio › Buildings**, for example one per house number. A new building in the tab **Buildings** takes the address of the property; you only change what differs, such as the house number. For the house number suffix, show the column **Suffix** there with the icon at the right of the list header. A building has a name, an address (with house number suffix and canton like the property), the **EGID** from the federal register of buildings and dwellings (each only once), a group (estate, block), year built, year renovated, floors, insurance value and volume. It has no status of its own: once the property is active, address and EGID of a saved building are read only; you change them with **Change master data** and give the reason. The last building of a property cannot be archived. Under **Note** in the tab **Values** you write what only you need to know internally; it never stands in the lease or in a letter.

## Units

Units are apartments, offices, shops, parking spaces and anything else that is let. You find them in the tab **Units** of the property and under **Portfolio › Units**, where you also create new ones, in draft and for an active property. atrion proposes the next free number in the property; together with the property number the unit is called for example **12/101**. The search also finds it as «12-101» or «12 101». atrion builds the name from type, rooms, floor and position, such as «3.5-room apartment, 2nd floor left» or «Parking space in a garage 14». If the property has exactly one building, it is filled in; only outdoor units like an outdoor parking space need none. Every new unit comes with its [target rent](soll-mietzins.md). The usage comes from the unit type; the EWID from the GWR exists only for apartments, detached houses and studios. A building with active units cannot be archived. Over the interface, `unit_create_many` creates up to 500 units at once. If the GWR knows the dwellings of a building, **Create units from the GWR** creates them all at once (see [GWR](#gwr)). What only you need to know internally goes under **Note**; it never stands in the lease or in a letter.

The target rent, what the lease names besides the unit, and which numbers others give the unit, you keep in tabs of their own in the unit:

<div class="atrion-karten" markdown>
[**Target rent** Net rent and ancillary costs per unit, for many units at once and as a list.](soll-mietzins.md)
[**Unit for the lease** Name in the lease, ancillary rooms, shared use and note for the lease.](objekt-mietvertrag.md)
[**External numbers** Numbers of the meter reading company, for electricity, gas, water and the fibre outlet (OTO).](externe-nummern.md)
[**Fit-out and equipment** Fit-out standard, balcony, dishwasher and more, also as a filter.](ausstattung.md)
</div>

## Keys

The **Keys and numbers** tab in the unit shows the share by which the unit carries the costs of its property. atrion comes with two allocation keys: **Area** and **Value quota**. Each key takes its value from the unit: you enter the area once under **Location and size**, and the **Value quota** is at the top of the **Keys and numbers** tab. You change the value quota there while the property is in draft, afterwards with **Change master data**.

The table shows for each key where its value comes from (**Default from**), the **Value today** and, under **Overridden**, since when an override applies. Overridden lines are yellow. The bar **Share of the property** shows which part the unit carries today, for example “12.4 % of 612 m²”.

The **Keys** tab in the property shows all units together: one bar per key with a piece per unit, as wide as its share. Clicking a piece opens the unit. Below it, a table lists the value and the share in percent of each unit, in the same colours. If the value quotas add up to less than 1000 ‰, the rest is grey, for example “missing 50 ‰”. Overrides that apply today are included and marked in yellow. The tab appears as soon as a unit has a value.

If the share of a unit must differ from the default, add a line under **Overrides** with **Key**, **Value**, **From**, **Until** and **Reason**.

- A new override of the same key ends the running one the day before. When an override ends, the default applies again. The history is kept.
- A value is never negative, and **Until** is not before **From**.
- An override is not deleted; it gets an **Until** date. Only an atrion Administrator deletes one captured by mistake.
- You find the allocation keys under **Master data › Portfolio › Allocation keys**. The list is locked; more keys, for example for TV, heating or lift, will follow.
- Through the interface: `unit_read` returns with `allocation_keys` each key with its value today, its default and whether it is overridden. With `key_overrides` on `unit_create`, `unit_create_many` and `unit_update` you record overrides; entries with `id` change one, the interface never deletes one. You read the keys with `master_allocation_key_search`.

## Ownership

In the tab **Ownership** of the property, **Add party as owner** records who owns it: a party (person, company or community), its share as a fraction as in the land register, for example 1/3 or 50/1000, from when and whether it is the **lessor** in the leases. On every day the shares add up to at most the whole (three thirds are exactly 100 %; atrion calculates the percentage, which you show with the icon at the right of the list header), there is at most one lessor and the same party appears only once. Less than 100 % is allowed; the property then shows «Ownership incomplete (90 %)» and the filter **Ownership incomplete** finds it. When the property ends, open ownership ends on the same day. Through the interface, `ownership_create` also creates a new party, as for the mandate.

For a sale or an inheritance choose **End** in the row: last day, reason and optionally the successor, who owns from the next day with the same share and lessor role unless you change them. With two heirs, add the second one afterwards with **Add party as owner**. You correct a wrong entry with **Correct** (share, dates, lessor, reason) and a note; the rules of every day still hold. If the party does not exist yet, choose a contact in the dialog under **Or choose a contact**, or create a new one there; atrion forms the party from it. Every party shows its properties in the tab **Ownership**. Through the interface: `ownership_end` and `ownership_correct`.

## Condominium

If the property belongs to a mandate of the type **Condominium**, the community of condominium owners owns the property, and each unit also has owners of its own. The value quota stays on the unit (**Keys and numbers** tab); together the value quotas of a property add up to 1000 ‰.

**In the unit**, **Ownership** tab:

- **Add owner**: party (person, company or community, for example a married couple), **Share** as a fraction, from when, whether they **Lives there** in the unit, and a **Note**. A unit can have several owners, for example a parking space to 1/12. On each day the shares of a unit add up to at most 100 %. Instead of a party you can also choose a contact under **Or choose a contact**, even a new one. If the unit has no **Value quota** yet, you enter it here as well.
- **Change owner** (icon with two arrows in the row): last day, **End reason** (for example sale or inheritance) and the **Successor**, who takes over from the next day, with share and **Lives there**. With several heirs you add the others afterwards with **Add owner**. The previous owner stays in the list in grey.
- **Correct** (pencil in the row): share, dates and **Lives there** of an entry captured by mistake. Under **Why is it corrected?** you give the reason for the history.

![Owners of a unit with shares as fractions](../../../assets/screenshots/eigentum/02-objekt.png)

![Change the owner](../../../assets/screenshots/eigentum/03-eigentuemer-wechseln.png)

![Correcting the ownership of a unit](../../../assets/screenshots/eigentum/04-korrigieren.png)

Owners of units are never deleted, except with a property that is deleted as captured by mistake. You find all owners under **Condominiums › Owners**, with the filters **Chosen mandates**, **Valid today** and **Lives there**. **Condominiums › Real estate** lists all properties in condominium ownership with the sum of the value quotas and the number of units without an owner; what is still missing is yellow.

**In the property**, **Ownership** tab, under **Condominium units**: the house view shows the floors from top to bottom, for each unit its owners and its value quota; a unit without an owner is marked. Below it, a list shows number, name, value quota, owner, since when, address and use: **Lived in by the owner**, or else the status of the unit, for example **Vacant**. While units have no owner, add them one after the other with **Add owners unit by unit**: **Add and next unit** opens the next one right away. The **Value quotas** button at the top shows the total of the value quotas of the active units; if it is not 1000 ‰, it is yellow and reads **⚠ Value quotas**. The **Value quotas** check in the [Data quality](../../datenqualitaet/index.md) app finds such properties every week.

![Ownership tab of a condominium property](../../../assets/screenshots/eigentum/01-liegenschaft.png)

**The members of the community of condominium owners** are not maintained by hand: they follow from the owners of the units. Whoever owns a unit becomes a member on that day; whoever no longer owns one leaves, with the reason sale. The party says where its members come from, and atrion refuses changes by hand.

- When the property ends, the owners of its units end too. When a unit is archived, its owners end on its last day.
- A party that owns a unit cannot be archived.
- Through the interface: `unit_ownership_search` (with `at` for the reference date), `unit_ownership_read`, `unit_ownership_create`, `unit_ownership_end` (with successor) and `unit_ownership_correct`.

## Financing

In the **Finances** tab of the property, under **Financing**, you record its mortgages, for information only: atrion books nothing. Each mortgage is a line with **Lender** (a party, for example the bank), **Kind** (fixed-rate mortgage, variable mortgage or SARON mortgage), **Amount**, **Interest rate (%)**, **From** and **Until**, plus **Note** and, once shown with the icon at the right of the list header, **Notice period (months)** and **Collateral**. Below the list you see the total of the amounts and **Mortgages today**: the total of the mortgages running today.

- A mortgage that is repaid or replaced gets an **Until** date. It stays in the list in grey, so the history is kept.
- The amount must be greater than 0, the interest rate lies between -5 and 25 %, the notice period is not negative, and **Until** is not before **From**. Without a notice period the field stays empty.
- As an atrion User you add and change mortgages while the property is in draft or active. Only an atrion Administrator deletes one captured by mistake. You only see the mortgages of the mandates you may see.
- Interest and amortisation come later with accounting.
- Through the interface: `property_update` with `mortgages`. Entries with `id` change a mortgage, entries without `id` are added; the interface never deletes a mortgage. You read the kinds with `master_mortgage_type_search`.

## Vacancy and occupancy

From its creation until it is closed, every unit is occupied exactly once every day. Either an active [lease](../mietvertraege/index.md) occupies it, or it is a **vacancy** with a reason: first letting, renovation, vacant, not lettable or own use. The first vacancy starts with the property (in draft) or today; its reason is «vacant», for a new building choose «first letting». When you activate a lease, the vacancy ends on the day before the lease starts. After the end of the lease it begins again. So you change it only where no lease is running.

The tab **Occupancy** of the unit shows all periods, with the reason of a vacancy in the column **Vacancy**. You show **Kind**, **Planned until**, **Available from** and **Duration (days)** with the icon at the right of the list header.

- **Change vacancy** on the unit: from a day with a new reason, optionally planned until and available from, for example «from 1 April renovation until 30 June». The running vacancy ends the day before; the day may lie in the future.
- **Correct** on the occupancy: reason, start, planned until and available from of a wrong entry, with a note for the history. The previous occupancy follows the new start, no gap appears.
- **Archive** (atrion Administrator): in the dialog **Archive unit**, with its last day, yesterday or earlier, and a reason; you confirm with **Archive** again. The occupancy ends that day; the unit is then «ended» and archived. The reason shows on the unit under **End reason**. If the unit was merged with another or split, choose the new ones in the dialog under **Followed by**. They then name the old one under **Follows**, although it is archived.

Nobody sets the **status** of a unit by hand: atrion derives it every night from the occupancy (**Vacant**, **Lease in preparation**, **Let**, **Notice given**, **Lived in by the owner**, **Own use**, after archiving **Ended**). With the reason own use, the unit shows **Own use** instead of vacant and does not count as vacant. You find the vacant units under **Portfolio › Units** with the filter **Vacant**, those in own use with the filter **Own use**; the list shows the vacancy reason of each vacant unit. The key figure **Vacant units** on property and mandate counts only reasons that count in the vacancy rate (first letting and vacant). When the property ends, the occupancies of its units end on the same day, and its units are «ended» from the next day, also before they are archived. The filter **Ended** shows them. No new vacancy begins.

## GWR

Take the EGID of the buildings and the EWID of the dwellings from the federal register of buildings and dwellings (GWR) instead of typing them.

- **Look up in the GWR** in the building: atrion searches the building by its address (or by its EGID, if already set) and shows the hits, best first. With **Take** in a row, atrion sets EGID, year built and floors; what the GWR does not know stays as it is.
- **Propose EWIDs** in the building, once it has an EGID: atrion compares the dwellings in the GWR with the units without EWID, by floor, rooms, area, dwelling number and position (left, right, middle). If a match is clear, atrion takes the EWID right away and tells you how many units got one. The others are listed with their proposal as findings of the check **Missing GWR ids** in the [Data Checks](../../datenqualitaet/befunde-bearbeiten.md) app.
- **Create units from the GWR** in the building, once it has an EGID and the property is in draft or active: atrion first asks for the [target rents](soll-mietzins.md) and creates an apartment for every dwelling the GWR lists for the building that is not a unit yet, with EWID, floor, rooms, area and the dwelling numbers. Number and name come as for any new unit. Check unit type, name and name in the lease afterwards, for example for a studio. A second click creates nothing twice.
- You find buildings without EGID under **Portfolio › Buildings** with the filter **Without EGID**, and units without EWID under **Portfolio › Units** with the filter **Without EWID**. Connected programs read the whole checklist with the best proposal per entry through `gwr_missing` and take or dismiss proposals with `gwr_take` and `quality_finding_ignore`. An EWID that has meanwhile been given in the building is not taken a second time. The [Data Checks](../../datenqualitaet/index.md) app looks them up in the GWR regularly and lists them with a proposal as findings of the check **Missing GWR ids**. There you take the best proposal with **Apply** or dismiss it with **Dismiss**. A dismissed proposal stays dismissed when the check runs again; it only comes back when you look the building up by hand with **Look up in the GWR**. Further checks compare buildings, units and EGRID with the GWR.

If the GWR does not answer, atrion changes nothing and tells you; answers are kept for one day.

## Fields in brief

| Tab | Field | What it means |
|---|---|---|
| Unit, top | **Position** | Left, middle, right and so on; it becomes part of the name |
| Unit, top | **Area (m²)** | The lettable area; the allocation key **Area** takes it over |
| Unit, **Keys and numbers** | **EWID** | Federal dwelling id, 1 to 999, within the building's EGID |
| Unit, **Keys and numbers** | **Physical** and **Administrative dwelling number** | The dwelling numbers as the GWR keeps them. By the rule of the Federal Statistical Office, a merged or split dwelling gets a new EWID and a new administrative number |
| Unit, **Lease** | **Name in the lease** | When empty, the name of the unit applies |
| Unit, **Lease** | **Ancillary rooms** and **Shared use** | Rooms the tenant uses alone, for example a cellar compartment, and rooms the tenant shares, for example the laundry room |
| Unit, **Keys and numbers** | **Value quota (‰)** | Share in the condominium, per mille |
| Property, **Ownership** | **Form of ownership** | As in the land register. atrion proposes it from the parties that own the property today: one party sole ownership, several co-ownership, a community of heirs or a simple partnership joint ownership. If the land register says otherwise, change it |
| Property, **Finances** | **Genuine option (art. 22 VAT Act)** | The rents are taxed by a genuine option |
| Property, **Finances** | **Opted for the whole property (100 %)** | The option covers every unit, the input tax share is 100 % |
| **History**, **Import** | **Import source**, **Import reference**, **Internal import key** | Where an imported record comes from: the legacy system, the number people saw there and its key in that system. The section is collapsed below the changes, only on imported records |
| **History**, **System** | ID, created and changed | Who created the record and last changed it, and when |
| **History** | | Every change with person, channel, value before and after, newest first. A change appears about a minute after saving |

## Status

A new property is in the status **Draft**. An atrion Administrator takes it further with the buttons:

- **Activate**: the mandate must be active; if something is missing, atrion shows everything at once.
- **Ask for activation** (atrion User): you ask for the activation. atrion creates a to-do for each responsible person of the teams of the mandate and its management unit who is an atrion Administrator, otherwise for every atrion Administrator. While the request is open, no second one is added.
- **End**: last day of the management and the reason, for example sale or demolition. If the day still lies ahead, the property keeps its status until then. This also works in draft, for example for a property the previous system no longer managed. See [Ending a property](#ending-a-property).
- **Take back end**: before the last day and after it, as long as the property is not archived.
- **Archive**: in draft or after the end; the analytic account becomes inactive.
- **Delete mistake**: only in draft and without bookings, with the analytic account.

From the status **Active**, number, name, address, type, EGRID and start are read only in the form. You change them with **Change master data** and give the reason; it then shows in the history. REST and MCP need it too: they send it as `reason`. The same holds for saved buildings (EGID, address) and units (number, building, type, usage, EWID, value quota) of an active property; you can add new ones at any time. Otherwise a property is never deleted but archived.

The interface offers the same functions: REST at `/api/atrion/v1/properties` and the MCP tools `property_search`, `property_read`, `property_create`, `property_update`, `property_activate`, `property_end`, `property_reactivate` and `property_archive` as well as `building_search`, `building_read`, `building_create`, `building_update`, `building_archive`, for units `unit_search`, `unit_read`, `unit_create`, `unit_create_many`, `unit_update` and `unit_archive` (filter `at` for a key date) and for the occupancy `occupancy_search`, `occupancy_read`, `occupancy_split_vacancy` and `occupancy_correct`, for the GWR `building_gwr_lookup`, `unit_gwr_suggest`, `gwr_missing`, `gwr_take` and `quality_finding_ignore`.

## Ending a property

When you no longer manage a property, for example after a sale, you end it. The tenants stay: you do not terminate their leases, you hand them over to the next management. You need the role **atrion Administrator** for this.

1. Open the property under **Management › Portfolio › Properties** and click **End**.
2. Enter the last day under **End of management** and the **Reason**.
3. If leases run longer, the dialog names them under **Leases that run on**, and you see how many deposits have to be handed over too. Tick **Hand over to the next management**.

    ![Ending a property on a day to come](../../../assets/screenshots/liegenschaft-beenden/01-dialog.png)

4. Click **End**.

Until and including the last day you manage the property as usual: it stays **Active** or **Draft**, and you can terminate leases, add new ones and adjust rents. atrion only refuses what begins after that day. In the night after it, atrion ends the property by itself. A day that has already passed ends it at once. If the day moves, click **End** again and enter the new one.

![Property with a recorded end and the button Take back end](../../../assets/screenshots/liegenschaft-beenden/02-ende-erfasst.png)

**Management › Portfolio › Properties** shows which properties end soon, with the filter **End recorded**.

![Properties with the filter End recorded](../../../assets/screenshots/liegenschaft-beenden/03-filter.png)

This is what happens with the end:

| What | What happens to it |
|---|---|
| Running leases | They end with you on the last day, without a termination, and show **Management handed over**. |
| Leases in draft or with a later start | atrion archives them. |
| Deposits | They stay recorded. atrion does not ask you to release them, because they go to the next management. |
| Units and ownership | They end on the same day. No vacancy follows. |
| Target rents that apply only later | atrion archives them. |

**Management › Leases › Leases** shows all leases handed over with the filter **Management handed over**, the archived ones too.

![Lease with the status Management handed over](../../../assets/screenshots/liegenschaft-beenden/04-uebergeben.png)

**Was the end a mistake?** Click **Take back end** in the property and confirm. This works before the last day and after it. Ownership, occupancy, planned vacancies, target rents and the leases handed over run on as before; what you have corrected since stays corrected, and a unit archived since stays archived.

**Does a tenant give notice after the handover?** If the property is not archived yet, it takes three steps: take back the end of the property, change the lease, then end the property again and hand over the leases. If it is archived, the lease changes only at the next management.

**Do you manage an archived property again?** Create a new property with a number of its own. The archived one does not come back and keeps the EGRID and the EGIDs.

**If atrion refuses**

| Message | What you do |
|---|---|
| "Leases do not end by …" | Tick **Hand over to the next management**, or first terminate the leases that really are to end. |
| "The lease … is handed over with the management of …" | A lease handed over cannot be terminated. Follow the three steps described above and in the message. |
| "The management of … ends on …: nothing begins there after that day." | Choose an earlier start, or move the end of the property. |
| "The mandate … ends on …: its properties end by then." | Choose this day or an earlier one for the property. |
| "The property … ends with the mandate …" when taking back | Take back the [termination of the mandate](../mandate/mandat-kuendigen.md). |
| "The mandate … is not active" when taking back | Take back the termination of the mandate first. |

If the whole mandate ends, you end its properties in one go: [Terminating a mandate](../mandate/mandat-kuendigen.md).
