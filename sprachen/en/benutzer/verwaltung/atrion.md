---
modul: atrion
version: 20.0.3.0.0
quelle: 04a4eee
description: "The atrion app: mandates, parties, contacts, management units and master data for property management on Odoo."
---

# atrion

The heart of property management: mandates, the contacts and parties that own them, and the organisation of your management company.

## Purpose

With atrion you take the mandates of your management company from draft to archive, with the legal owner, the management unit and every change of status in the history. Contacts are people and companies with a Swiss address, salutation, communication and bank accounts. Parties bring contacts together, for example a married couple or a community of heirs, with the role and share of every member.

| App on the home page | What it contains |
|---|---|
| **Management** | **Overview** (the app opens on it), **Portfolio** (mandates, properties, buildings, units and data checks), **Condominiums** (properties in condominium ownership and owners of the units) and **Contacts** (contacts and parties) |
| **Administration** | **Master data** (the selection lists for contacts, mandates, parties and the portfolio, and the official Swiss **Registers**), **Access** (who sees what, users, teams and management units), **Interfaces** (API, MCP and AI), **Monitoring** (checks, pre-check and audit) and **Settings**; everyone only sees what they have a right for |

## Installation

Search for *atrion* under **Apps** and install it. atrion brings its areas as modules of their own and installs them all: foundation (management units, teams, rights), master data, contacts and parties, mandates, portfolio and data checks. You only install atrion. The pre-check must be entirely green first: atrion checks this itself during installation and does not install as long as one item is red. It is step 3 of the setup and needs, among others, the [audit](../administration/audit/audit_trail.md), [Company or person](kontakte-und-parteien/partner_company_manual.md), the Swiss apps for [personal data](kontakte-und-parteien/l10n_ch_person.md), [company data](kontakte-und-parteien/l10n_ch_company.md), [addresses](kontakte-und-parteien/l10n_ch_address.md), [Localities and municipalities](../stammdaten/l10n_ch_locality.md) and the [bank master](../stammdaten/l10n_ch_bank_master.md), plus the Swiss registers for companies from ZEFIX and buildings from the GWR.

## Features

| Feature | Where |
|---|---|
| [Overview](uebersicht.md) | **Management › Overview**, the start page of the app |
| [Finding mandates](mandate/mandate-finden.md) | **Management › Portfolio › Mandates** |
| [Creating a mandate](mandate/mandat-anlegen.md) | **Management › Portfolio › Mandates › New** |
| [Activating a mandate](mandate/mandat-aktivieren.md) | **Activate** button in the mandate; as atrion User **Ask for activation** |
| [Terminating a mandate](mandate/mandat-kuendigen.md) | **Terminate** and **Take back termination** buttons in the mandate |
| [Archiving a mandate](mandate/mandat-archivieren.md) | **Archive** and **Reactivate** buttons in the mandate |
| [Working on findings of the data checks](../datenqualitaet/befunde-bearbeiten.md) | **Management › Portfolio › Data Checks**, **Apply** and **Dismiss** also for several selected findings |
| [Setting up the data checks](../datenqualitaet/pruefungen-einstellen.md) | **Administration › Monitoring › Checks** (atrion Administrator), **Check now** button for the selected checks |
| [Creating a contact](kontakte-und-parteien/kontakt-anlegen.md) | **Management › Contacts › Contacts › New** |
| [Viewing a contact](kontakte-und-parteien/kontakt-ansehen.md) | **Management › Contacts › Contacts** |
| [Maintaining a contact](kontakte-und-parteien/kontakt-pflegen.md) | **Management › Contacts › Contacts**, fields **Email**, **Phone** and **Website**, tabs **Further communication** and **Addresses** |
| [Contact persons of a company](kontakte-und-parteien/ansprechpersonen.md) | **Contact persons** tab of a company, button **Add contact person** |
| [Relations between contacts](kontakte-und-parteien/beziehungen.md) | **Relations** tab of a contact, buttons **Add relation**, **End** and **Correct** |
| [Recording a party](kontakte-und-parteien/partei-anlegen.md) | **Management › Contacts › Parties › New** |
| [Viewing parties](kontakte-und-parteien/parteien.md) | **Management › Contacts › Parties** |
| [Management units](organisation/verwaltungen.md) | **Administration › Access › Management units** |
| [Creating a management unit](organisation/verwaltung-anlegen.md) | **Administration › Access › Management units › New** |
| [Portfolio: properties, buildings, units, ownership, vacancy](bestand/index.md) | **Management › Portfolio** |
| [Target rent](bestand/soll-mietzins.md) | **Rent** tab in the unit, **Management › Portfolio › Rents** |
| [Unit for the lease](bestand/objekt-mietvertrag.md) | **Lease** tab in the unit: name, ancillary rooms, shared use, note |
| [External numbers of a unit](bestand/externe-nummern.md) | **External numbers** tab in the unit |
| [Allocation keys of a unit: area, value quota, overrides](bestand/index.md#keys) | **Keys** tab in the unit and in the property |
| [Mortgages of a property](bestand/index.md#financing) | **Financing** tab in the property, for information only |
| [Condominium: owners of the units, house view, value quotas](bestand/index.md#condominium) | **Owners** tab in the unit, **Condominium units** tab and **Value quotas** button in the property, **Management › Condominiums** |
| [EGID and EWID from the GWR](bestand/index.md#gwr) | Buttons **Look up in the GWR**, **Propose EWIDs** and **Create units from the GWR** in the building, filters **Without EGID** and **Without EWID** in the **Portfolio** |
| [How it fits together](organisation/index.md) | Management company, management unit, mandate, property, building, unit |
| [Who sees what](../administration/berechtigungen/wer-sieht-was.md) | **Administration › Access › Who sees what**, the start page of the app |
| [Creating a team](../administration/berechtigungen/team-anlegen.md) | **Administration › Access › Teams › New** |
| [People of a management unit](../administration/berechtigungen/personen-einer-verwaltung.md) | **Administration › Access › Management units**, **Users** tab |
| [Management units and teams of a person](../administration/berechtigungen/verwaltungen-einer-person.md) | **Administration › Access › Users** |
| [Master data at a glance](../stammdaten/stammdaten-uebersicht.md) | **Master data**, all lists (atrion Administrator) |
| [Viewing master data](../stammdaten/stammdaten-ansehen.md) | **Administration › Master data › Contacts, Mandates, Parties, Portfolio** (atrion Administrator) |
| [Maintaining master data](../stammdaten/stammdaten-pflegen.md) | **Administration › Master data ›** list **› New** |
| [Postcodes, municipalities, districts and streets](../stammdaten/l10n_ch_locality.md) | **Administration › Master data › Registers**, read only |
| [Bank master](../stammdaten/l10n_ch_bank_master.md) | **Administration › Master data › Registers › Bank master**, read only |
| [Viewing the history](../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) | **History** tab in every atrion record |

At the top of every form, buttons lead to what belongs to it, for example in a mandate to the management, the ownership, the properties, buildings, units and vacant units, in a party to its contacts, properties and mandates and in a contact to its parties and properties. Every button shows the number; if there is only one record, it opens it directly.

Every record in atrion has the **History** tab with its changes and events from the [audit](../administration/audit/audit_trail.md): when, who, through which channel, before and after. Changes appear there about one minute after saving.

Contacts, parties, mandates, properties, buildings and units are never deleted, only archived; only a mistake can be deleted. If something stands in the way of archiving, atrion names all reasons at once in a numbered list, also with the **Archive** button under **Actions** in a list and through the interface.

Everything you do in the interface, connected programs and AI assistants can do just the same through the [atrion API](../../api/atrion_api.md), with the same rules and rights.

## Settings

Under **Settings › atrion**, block **Numbering**, you set which number the next new management unit, mandate and property gets:

| Setting | Meaning |
|---|---|
| **Management unit numbers** | Number of the next new management unit (from 1 by default) |
| **Mandate numbers** | Number of the next new mandate (from 1001 by default) |
| **Property numbers** | Number of the next new property (from 1 by default) |

atrion skips numbers already in use. The company that manages is the main company of the database. How long a mandate is kept is stated in the mandate (10 years by default).

## Access rights

| Role | May |
|---|---|
| **atrion User** | View, create and edit mandates, parties, contacts and the portfolio, ask for the activation of a mandate or property, view the **Registers** under **Master data**; sees the mandates of their own management units (see [Permissions](../administration/berechtigungen/index.md)) and those they opened while they are in draft |
| **atrion Administrator** | In addition activate, terminate, archive and reactivate mandates, correct memberships and owners of units, delete mortgages and key overrides captured by mistake, maintain management units and master data, set up and start data checks and use the **Administration** app, including **API** and **MCP** with their calls in the audit log; sees all mandates |

You set the role under [Setting access rights](../administration/zugriffsrechte-setzen.md) in the **atrion** section. With atrion, the administration account also gets **Audit: Administrator**, so that it sees the whole audit with its configuration. Personal details such as date of birth or nationality are only visible to people with the corresponding right.
