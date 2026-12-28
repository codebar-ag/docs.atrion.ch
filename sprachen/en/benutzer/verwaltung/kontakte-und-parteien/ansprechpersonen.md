---
description: "Contact persons of a company in atrion: who works for the company, with occupation, phone and email in the Contact persons tab."
---

# Contact persons of a company

For a company you record who works for it and whom you call, for example the property manager at the pension fund or the caretaker of a company.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open the company under **Management › Contacts › Contacts** and choose the **Contact persons** tab. It appears for companies only and shows each person with occupation, phone and email.

    ![Contact persons tab of a company](../../../assets/screenshots/ansprechpersonen/01-reiter.png)

2. Click **Add contact person**. atrion opens a new contact that already belongs to the company and takes over its language. Enter first and last name, and in the **Person** tab under **Occupation** what the person does at the company, for example Accounting. Save with **Save**.

    ![New contact person with occupation](../../../assets/screenshots/ansprechpersonen/02-neue-person.png)

3. Back in the company, the person is listed in the **Contact persons** tab, their occupation in the **Occupation** column. A click on the name opens them.

    ![The contact person in the company's list](../../../assets/screenshots/ansprechpersonen/03-liste.png)

## Notes

- A contact person is a contact of their own with address, phone, email and history. You maintain phone and email there like for any contact (see [Maintaining a contact](kontakt-pflegen.md)).
- **Same address as the company:** If you leave the person's address empty or enter the same one, the company's address applies to them. When the company moves, the person moves with it, an archived one too.
- **Address of their own:** If one detail differs, for example the street, the house number suffix, a **c/o** of their own or another **PO box**, the whole address is the person's own. It stays, even when the company moves, and the person remains a contact person. For the company's address to apply again, empty the person's whole address and save, or enter exactly that of the company. Emptying a single detail is not enough.
- **Another company:** If you choose another company for the person, they take over its address if they had that of the old company or none so far. An address of their own stays.
- What you enter for the person never changes the company. You change its address in the company itself.
- An archived contact person stays in the list in grey, so you can see who was responsible before.
- Shareholders and owners of a company are not recorded here. Who owns a property is in the **Ownership** tab of the property (see [Portfolio](../bestand/index.md#ownership)).
- Through the interface you create a contact person with `contact_create` and the company under `company`.
