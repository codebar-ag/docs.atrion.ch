---
modul: l10n_ch_address
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Swiss addresses: c/o, PO box, house number suffix, address block by the rules of Swiss Post, address types with validity and moves."
---

# Swiss addresses

Addresses as Swiss Post requires them, with several addresses per contact and their validity.

## Purpose

Letters of a property manager go to correspondence addresses, invoices to invoice addresses, payouts to other addresses, and tenants move. This app gives every contact the address block by the rules of Swiss Post and further addresses with type and validity. It contains nothing that only atrion needs and can be used in any Swiss Odoo instance.

## Installation

Installed automatically with [atrion](../atrion.md). On installation every existing contact gets its address block.

## Features

| Feature | Where |
|---|---|
| [Enter an address](kontakt-anlegen.md) | Contact in **Management › Contacts › Contacts**; in the other apps tab **Swiss address** |
| [Maintain further addresses](kontakt-pflegen.md) | Contact, tab **Addresses** |
| [View address types](../../stammdaten/stammdaten-ansehen.md) | **Administration › Master data › Contacts › Address types** |

What the app brings:

- **Address fields:** house number suffix (12a), c/o, PO box with or without number.
- **Address block** by the rules of Swiss Post: name, name addition, c/o, street, PO box on the second-to-last line, postcode and town, the country for addresses abroad. The word for the PO box follows the language of the contact (Postfach, Case postale, Casella postale). If the block has more than six lines, atrion shows a warning. With **Address block by hand** the block stays as you type it.
- **Address types:** correspondence, invoice, delivery, payout and other. Odoo finds invoice and delivery addresses as usual.
- **Validity:** every address has a valid from and a valid until. Correspondence and payout addresses of a contact never overlap; it can have any number of invoice, delivery and other addresses. If there is no valid invoice address, the correspondence address applies, otherwise the main address.
- **Move:** the new address applies from a date on, the old one is kept as an ended address.

## Settings

None. The address types come with the app and cannot be changed.

## Access rights

Everyone who may edit contacts.
