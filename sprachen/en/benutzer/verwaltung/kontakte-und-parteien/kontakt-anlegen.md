---
description: "Create a contact in atrion: record person or company, name, address, language and notification channel. Step by step with pictures."
---

# Creating a contact

Record a person or company as a contact in atrion, for example an owner.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open **Management › Contacts › Contacts**. The list shows every contact with number, name, postcode, town, email and phone. Click **New**.

    ![Open Management › Contacts › Contacts](../../../assets/screenshots/kontakt-anlegen/01-liste.png)

2. For a person, leave the **Company** switch off and enter **First name** and **Last name** in the **Person** tab; for a company, switch it on and enter the name at the top. Below, you record **Address**, **Language**, **Notification channel** and further details, and save with **Save**.

    ![For a person, leave the Company switch off and enter first and last name in the Person tab](../../../assets/screenshots/kontakt-anlegen/02-formular.png)

## Notes

- atrion builds the salutation, for example "Dear Nina", from gender, title and name.
- You enter **Email**, **Phone** and **Website** directly in the form, further numbers and addresses (invoice, correspondence) in the **Addresses and communication** tab, bank details in the **Bank** tab. You can [show](../../im-alltag/finden-und-ordnen/spalten-anpassen.md) the columns **Valid until** and **Usage**.
- Seldom used fields are behind **More details**: for the address the supplement, c/o, PO box, canton and country, beside it website, tags and search key. Once one is filled in you always see it, canton and country as soon as the address is abroad. Lease, property, building and unit work the same way.
- If a PO box has no number, tick **PO box without number** and leave **PO box** empty: the address block then says only «PO box», in the language of the contact. If the field holds a number, that number counts. An address with a PO box needs no street.
- Date of birth, nationality and other personal details are only visible to people with the corresponding right.
- atrion assigns the contact number (for example K-10028) when saving.
- If name and town, date of birth or UID match an existing contact, the form warns you and names it, at the top and right where you type the name. If it is the same one, open it instead of creating a second one. If you save anyway, the audit records it.

    ![Warning about a contact that exists already](../../../assets/screenshots/kontakt-anlegen/03-doppelt.png)

- A postcode in Switzerland or Liechtenstein has 4 digits, in other countries at most 10 letters and digits. Street, second address line, town and c/o have at most 128 characters each. If something is longer, atrion does not save and names the field. The same applies to properties and buildings and through the interface.
