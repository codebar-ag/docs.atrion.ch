---
modul: partner_company_manual
version: 20.0.1.0.1
quelle: 65ef1558
description: "Company or Person: keep every contact in atrion as a company or a person, including an association or a company without a VAT number."
---

# Company or Person

Every contact can be kept as a company or as a person, even without a VAT number.

## Purpose

Odoo only makes a contact a company if it has a VAT number. In property management, however, there are many companies without one: associations, foundations, communities of condominium owners or small companies below the tax threshold. With this app you choose yourself whether a contact is a company or a person.

## Installation

Installed automatically with [atrion](../atrion.md). Existing contacts keep their setting during installation.

## Features

| Feature | Where |
|---|---|
| [Company or person](firma-oder-person.md) | Contact in **Contacts** (Person/Company) or **Management › Contacts › Contacts** (**Company** switch) |

A VAT number does not turn a person in atrion into a company: a private person can be liable for VAT too. The form under **Management › Contacts › Contacts** shows the number for people and companies. The type can be set during an import and through the interface for programs. If it is missing for a new contact with a VAT number, the contact becomes a person when it has a first or last name, otherwise a company.

## Settings

None.

## Access rights

Everyone who may edit contacts.
