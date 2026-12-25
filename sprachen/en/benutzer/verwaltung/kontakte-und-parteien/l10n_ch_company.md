---
modul: l10n_ch_company
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Swiss company data: UID with check digit, commercial register number and the official legal forms."
---

# Swiss company data

Company data of a contact as the commercial register and the UID register know them.

## Purpose

Owners, tradespeople and insurers are often companies. This app gives every contact the enterprise identification number (UID), the commercial register number and the legal form from the official list of the Federal Statistical Office. It contains nothing that only atrion needs and can be used in any Swiss Odoo instance.

## Installation

Installed automatically with [atrion](../atrion.md).

## Features

| Feature | Where |
|---|---|
| [Enter company data](kontakt-anlegen.md) | Contact in **Management › Contacts › Contacts**, tab **Company**; in the other apps next to the job position |
| [View company data](kontakt-ansehen.md) | Contact, tab **Company** |
| [View legal forms](../../stammdaten/stammdaten-ansehen.md) | **Administration › Master data › Contacts › Legal forms** |

What the app brings:

- **UID** in the format CHE-123.456.789. atrion checks the check digit and also accepts the number without dots and hyphen. If a contact has a Swiss VAT number (CHE-123.456.789 MWST) and no UID yet, atrion takes it from there. The UID is stored where Odoo also needs it for electronic invoices.
- **Commercial register number**, for example CH-020.3.012.345-6.
- **Legal form** from the official list of 38 legal forms with their four-digit code, for example the company limited by shares (0106). Each one says whether it is entered in the commercial register.

In the contact search you find a company by its UID and group by legal form.

## Settings

None. The list of legal forms comes with the app and cannot be changed.

## Access rights

Everyone who may edit contacts.
