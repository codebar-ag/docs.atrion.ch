---
modul: atrion
version: 20.0.3.0.0
quelle: f191fce9
description: "The atrion app: mandates, parties, contacts, management units and master data for property management on Odoo."
---

# atrion

The heart of property management: mandates, the contacts and parties that own them, and the organisation of your management company.

## Purpose

With atrion you take the mandates of your management company from draft to archive, with the legal owner, the management unit and every change of status in the history. Contacts are people and companies with a Swiss address, salutation, communication and bank accounts. Parties bring contacts together, for example a married couple or a community of heirs, with the role and share of every member.

| App on the home page | What it contains |
|---|---|
| **Management** | **Overview** (the app opens on it), **Mandates** (management units and mandates), **Portfolio** (properties, buildings, units), **Leases**, **Condominiums** (properties in condominium ownership and owners of the units), **Contacts** (contacts and parties) and **Settings** |
| **Permissions** | Who sees what, teams, their members and which mandates they look after; for atrion Administrator only |
| **Master data** | The selection lists for contacts, mandates, parties and the portfolio, in alphabetical order, and under **Registers** the official Swiss directories |

## Installation

Search for *atrion* under **Apps** and install it. atrion brings its areas as modules of their own and installs them all: foundation (management units, teams, rights), settings, master data, contacts and parties, mandates, portfolio, leases, data checks and the link to accounting. The other apps of the suite follow: API and MCP, AI, Kai, documents, lease forms, inbox and data protection; usually your hosting partner installs everything in one go. The pre-check must be entirely green first: atrion checks this itself during installation and does not install as long as one item is red. It is step 3 of the setup and needs, among others, the [audit](../administration/audit/audit_trail.md), [Company or person](kontakte-und-parteien/partner_company_manual.md), the Swiss apps for [personal data](kontakte-und-parteien/l10n_ch_person.md), [company data](kontakte-und-parteien/l10n_ch_company.md), [addresses](kontakte-und-parteien/l10n_ch_address.md), [Localities and municipalities](../stammdaten/l10n_ch_locality.md) and the [bank master](../stammdaten/l10n_ch_bank_master.md), plus the Swiss registers for companies from ZEFIX and buildings from the GWR.

## Features

| Feature | Where |
|---|---|
| [Overview](uebersicht.md) | **Management › Overview**, the start page of the app |
| [Finding mandates](mandate/mandate-finden.md) | **Management › Mandates › Mandates** |
| [Creating a mandate](mandate/mandat-anlegen.md) | **Management › Mandates › Mandates › New** |
| [Activating a mandate](mandate/mandat-aktivieren.md) | **Activate** button in the mandate; as atrion User **Ask for activation** |
| [Terminating a mandate](mandate/mandat-kuendigen.md) | **Terminate** and **Take back termination** buttons in the mandate |
| [Archiving a mandate](mandate/mandat-archivieren.md) | **Archive** and **Reactivate** buttons in the mandate |
| [Working on findings of the data checks](../datenqualitaet/befunde-bearbeiten.md) | **Data Checks › Findings** app, **Apply** and **Dismiss** also for several selected findings |
| [Setting up the data checks](../datenqualitaet/pruefungen-einstellen.md) | **Data Checks › Configuration** (atrion Administrator), **Check now** button for the selected checks |
| [Confirm the bank accounts of the mandates](../datenqualitaet/index.md#confirming-the-bank-accounts-of-the-mandates) | Mandate or contact, tab **Bank**, button **Confirm**, or **Data Checks › Findings**, button **Confirm accounts** |
| [Changing the master data of an active mandate](mandate/mandat-anlegen.md#notes) | **Change master data** button in the mandate |
| [Creating a contact](kontakte-und-parteien/kontakt-anlegen.md) | **Management › Contacts › Contacts › New** |
| [Viewing a contact](kontakte-und-parteien/kontakt-ansehen.md) | **Management › Contacts › Contacts**; from the **Contacts** app with **Open in atrion** |
| [Maintaining a contact](kontakte-und-parteien/kontakt-pflegen.md) | **Management › Contacts › Contacts**, fields **Email**, **Phone** and **Website**, tab **Addresses and communication** |
| [Contact persons of a company](kontakte-und-parteien/ansprechpersonen.md) | **Contact persons** tab of a company, button **Add contact person** |
| [Relations between contacts](kontakte-und-parteien/beziehungen.md) | **Relations** tab of a contact, buttons **Add relation**, **End** and **Correct** |
| [Recording a party](kontakte-und-parteien/partei-anlegen.md) | **Management › Contacts › Parties › New** |
| [Viewing parties](kontakte-und-parteien/parteien.md) | **Management › Contacts › Parties** |
| [Management units](organisation/verwaltungen.md) | **Management › Mandates › Management units** |
| [Creating a management unit](organisation/verwaltung-anlegen.md) | **Management › Mandates › Management units › New** |
| [Portfolio: properties, buildings, units, ownership, vacancy](bestand/index.md) | **Management › Portfolio** |
| [End a property, hand over its leases](bestand/index.md#ending-a-property) | **End** and **Take back end** buttons in the property (atrion Administrator) |
| [Leases: tenant, rent, deposit, termination, rent roll](mietvertraege/index.md) | **Management › Leases** |
| [Target rent](bestand/soll-mietzins.md) | **Rent** tab in the unit, **Management › Portfolio › Target rents** |
| [Unit for the lease](bestand/objekt-mietvertrag.md) | **Lease** tab in the unit: name, ancillary rooms, shared use, note |
| [External numbers of a unit](bestand/externe-nummern.md) | **Keys and numbers** tab in the unit |
| [Fit-out and equipment of a unit](bestand/ausstattung.md) | **Fit-out** section in the unit, filters in **Management › Portfolio › Units** |
| [Allocation keys of a unit: area, value quota, overrides](bestand/index.md#keys) | **Keys and numbers** tab in the unit, **Keys** tab in the property |
| [Mortgages of a property](bestand/index.md#financing) | **Finances** tab in the property, for information only |
| [Condominium: owners of the units, house view, value quotas](bestand/index.md#condominium) | **Ownership** tab in the unit and in the property, **Value quotas** button in the property, **Management › Condominiums** |
| [EGID and EWID from the GWR](bestand/index.md#gwr) | Buttons **Look up in the GWR**, **Propose EWIDs** and **Create units from the GWR** in the building, filters **Without EGID** and **Without EWID** in the **Portfolio** |
| [How it fits together](organisation/index.md) | Management company, management unit, mandate, property, building, unit |
| [Settings](atrion_settings.md) | **Management › Settings** (atrion Administrator) |
| [Who sees what](../administration/berechtigungen/wer-sieht-was.md) | **Permissions › Who sees what**, the start page of the app |
| [Creating a team](../administration/berechtigungen/team-anlegen.md) | **Permissions › Teams › New** |
| [Who works for a management unit](../administration/berechtigungen/personen-einer-verwaltung.md) | **Management › Mandates › Management units**, **Teams** tab |
| [Teams of a person](../administration/berechtigungen/verwaltungen-einer-person.md) | **Permissions › Users** |
| [Master data at a glance](../stammdaten/stammdaten-uebersicht.md) | **Master data**, all lists (atrion Administrator) |
| [Viewing master data](../stammdaten/stammdaten-ansehen.md) | **Master data › Contacts, Mandates, Parties, Portfolio** (atrion Administrator) |
| [Maintaining master data](../stammdaten/stammdaten-pflegen.md) | **Master data ›** list **› New** |
| [Postcodes, municipalities, districts and streets](../stammdaten/l10n_ch_locality.md) | **Master data › Registers**, read only |
| [Bank master](../stammdaten/l10n_ch_bank_master.md) | **Master data › Registers › Bank master**, read only |
| [Viewing the history](../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) | **History** tab in every atrion record |

At the top of every form, buttons lead to what belongs to it, for example in a mandate to the management, the ownership, the properties, buildings, units and vacant units, in a party to its contacts, properties and mandates and in a contact to its parties and properties. Every button shows the number; if there is only one record, it opens it directly. If there is no room for all, the others are under **More**.

Every record in atrion has the **History** tab with its changes and events from the [audit](../administration/audit/audit_trail.md): when, who, through which channel, before and after. Changes appear there about one minute after saving.

Parties, mandates, properties, buildings and units are never deleted, only archived; only a mistake can be deleted, with the **atrion Administrator** role, in the web interface and through the interface (`delete_mistake`). You also archive a contact you no longer need. **Delete** removes it for good; that works only as long as nothing refers to it, for example no membership and no relation. If something stands in the way of archiving, atrion names all reasons at once in a numbered list, also with the **Archive** button under **Actions** in a list and through the interface.

Everything you do in the interface, connected programs and AI assistants can do just the same through the [atrion API](../../api/atrion_api.md), with the same rules and rights.

## Settings

The business settings, for example the numbering, are under **Management › Settings**, see [Settings](atrion_settings.md). The company that manages is the main company of the database. How long a mandate is kept is stated in the mandate (10 years by default).

The **Map view** of contacts is off. A person with administrator rights in Odoo switches it on under **Settings**, in the section for contacts, for everybody at once. The browser then sends the addresses of the contacts shown, those of tenants too, to OpenStreetMap (nominatim.openstreetmap.org), with a Mapbox token to Mapbox (api.mapbox.com). Clarify first whether you may do that.

## Access rights

| Role | May |
|---|---|
| **atrion User** | View, create and edit mandates, parties, contacts and the portfolio, archive contacts and parties, correct mistakes with a note, ask for the activation of a mandate or property, attach teams to a mandate, view the **Registers** under **Master data**, [export](../im-alltag/daten-austauschen/exportieren.md) lists; sees the mandates of their own teams (see [Permissions](../administration/berechtigungen/index.md)) and those they opened while they are in draft |
| **atrion Administrator** | In addition activate, terminate, archive and reactivate mandates, end properties, remove what was captured by mistake with **Delete mistake**, for example mandates in draft, parties, leases, mortgages and key overrides, maintain management units, teams, [settings](atrion_settings.md) and master data, enter the [consumer price index and the reference interest rate](../stammdaten/l10n_ch_rent_index.md) by hand, [confirm the bank accounts of the mandates](../datenqualitaet/index.md#confirming-the-bank-accounts-of-the-mandates), [enter AI prices and close AI months](../administration/ki/ki-kosten.md), set up and start data checks and use the **Permissions**, **API** and **MCP** apps, with their calls in the audit log; sees all mandates |

Which mandates someone sees depends only on these rights, not on the company switcher at the top right. A mandate chosen there only sets the filter **Chosen mandates** in the lists **Contacts**, **Parties**, **Mandates**, **Real estate**, **Buildings**, **Units**, **Owners of the units** and **Findings**. Remove it in the search to see everything from your mandates; if only the management company is chosen at the top right, or all entries are ticked, the lists open without it and show everything. Contacts and parties remain one shared address book: a new contact without a mandate appears as soon as you remove the filter. The filter **Without mandate** shows the contacts that belong to no mandate.

You set the role under [Setting access rights](../administration/zugriffsrechte-setzen.md) in the **atrion** section. With atrion, the administration account also gets **Audit: Administrator**, so that it sees the whole audit with its configuration. Personal details such as date of birth or nationality are only visible to people with the corresponding right.
