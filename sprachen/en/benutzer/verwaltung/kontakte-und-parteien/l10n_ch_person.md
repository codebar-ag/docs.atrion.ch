---
modul: l10n_ch_person
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Swiss personal data: name, gender, date of birth, place of origin, marital status and residence permit with official codes, plus salutation."
---

# Swiss personal data

Personal data of a contact as Swiss authorities and registers know them, with salutation and letter salutation in four languages.

## Purpose

A property manager needs more than a name from tenants, owners and heirs: date of birth, nationality, place of origin, marital status or the residence permit with its expiry. This app adds these details to every contact, with the official lists of the Swiss standards eCH-0011 and eCH-0006. It contains nothing that only atrion needs and can be used in any Swiss Odoo instance.

## Installation

Installed automatically with [atrion](../atrion.md).

## Features

| Feature | Where |
|---|---|
| [Enter personal data](kontakt-anlegen.md) | Contact in **Management › Contacts › Contacts**, tab **Person**; in the other apps also tab **Person** |
| [View personal data](kontakt-ansehen.md) | Contact, tab **Person** |
| [View the lists](../../stammdaten/stammdaten-ansehen.md) | **Administration › Master data › Contacts**: genders, marital statuses, residence permits |

What the app brings:

- **Name:** first name, last name, call name, academic title and name addition. The name of the contact is made from first and last name.
- **Gender** according to eCH-0011: male, female, unspecified.
- **Date of birth and death**, **nationality**, **place of origin** and **canton of origin**. Anyone with several places of origin enters them separated by commas; the canton of origin belongs to the first.
- **Marital status** according to eCH-0011, for example single, married, registered partnership or dissolved partnership.
- **Residence permit** according to eCH-0006 (B, C, Ci, F, G, L, N, S and others) with its expiry date and whether it was issued under the agreement with the EU/EFTA. Expired permits can be filtered in the search.
- **Salutation and letter salutation** in German, French, Italian and English, depending on the language of the contact, for example «Dear Dr Muster».

atrion checks that the date of birth is not in the future, the date of death not before it and the canton of origin is a Swiss canton.

## Settings

None. The lists come with the app and cannot be changed.

## Access rights

Date of birth and death, nationality, place of origin, marital status, employer and residence permit are sensitive personal data. Only those with the group **Personal data** see them. In atrion everyone with the role **atrion User** or **atrion Administrator** has it. Outside atrion the administration grants the group individually; the right to create contacts does not include it.
