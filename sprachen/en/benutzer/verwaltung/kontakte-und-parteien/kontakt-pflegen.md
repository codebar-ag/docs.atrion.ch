---
description: "Maintain a contact in atrion: change phone, email and website, add further numbers, record addresses with a validity period."
---

# Maintaining a contact

Add to the details of an existing contact, for example a new mobile number or a correspondence address.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open the contact under **Management › Contacts › Contacts**. You change name, address, language, notification channel and the main **Email**, **Phone** and **Website** directly in the form. An empty **Website** is behind **More details**.

    ![Open the contact under Management › Contacts › Contacts](../../../assets/screenshots/kontakt-pflegen/01-formular.png)

2. Further numbers and addresses, for example a second mobile number or a fax, go in the **Addresses and communication** tab under **Further communication**: click **Add a line**, choose the **Type** (for example Mobile) and enter the number or email address. Save with **Save**.

    ![Add a line under Further communication](../../../assets/screenshots/kontakt-pflegen/02-kommunikation.png)

3. At the top of the same tab you record further addresses, for example for correspondence or invoices, each with **Valid from** and **Valid until**.

    ![Record further addresses in the same tab](../../../assets/screenshots/kontakt-pflegen/03-adressen.png)

## Notes

- **Email**, **Phone** and **Website** at the top of the form are the contact's main details. The other apps see the same values, for example **Contacts** or the dialog for an email. atrion puts the phone number into international format, shows it in groups (+41 44 000 01 01) and writes the email address in lower case, as for the further entries.
- Switch a number that is no longer valid to inactive instead of deleting it. It stays grey in the list.
- Every change is shown in the chatter on the right and in the audit.
- You archive a contact you no longer need. That works only once it is no longer the legal owner of a mandate that is not archived and no longer a member of an active party. Otherwise atrion shows all reasons at once when you click **Archive**.
- What the checks of the [Data Checks](../../datenqualitaet/index.md) app find about a contact, for example a phone number in the wrong format or a possible duplicate, you see there under **Findings**.

## Merging contacts

If somebody was captured twice, an **atrion Administrator** turns two or three contacts into one.

1. Open **Management › Contacts › Contacts**, select the contacts with the boxes on the left and click **Merge** at the top.
2. Under **Contact that stays**, choose the right one and click **Merge**. The others are deleted.

    ![Merging two contacts](../../../assets/screenshots/kontakt-pflegen/04-zusammenfuehren.png)

- Memberships, addresses, bank accounts, mandates, history and import key move to the contact that stays. Phone, email and website of the others are kept as entries under **Further communication**.
- A bank account that comes from a deleted contact is no longer confirmed afterwards. Compare the IBAN and [confirm it again](../../datenqualitaet/index.md#confirming-the-bank-accounts-of-the-mandates). What is marked as disputed stays so.
- In the **History** tab, the collapsed section **Merged** names number and name of the former contacts and the day. Use the icon at the right of the list header to show import source, import reference and import key. The chatter also names the former contacts by number and name. An atrion Administrator also sees the **Former database id** there, by which the audit and the calls of an AI provider still name them; through the interface it is called `former_id`. That way an information request and an erasure also find what is recorded under the former contact.
- People with a user account and your own company are in atrion already. When an atrion Administrator creates such a contact through the interface, an import included, atrion takes over the existing one instead of creating a second: a person with the same name and the same email address, your own company with the same name and the same UID. Otherwise a second contact is created. Both are then in the list, and you merge them.
- A contact with a user account can only be merged with a contact that has the same email address, because a new password is sent there. With a different address, the right to manage user accounts is needed.
- atrion refuses when they cannot be the same, for example a person and a company. It also does not merge an anonymised contact, or two contacts that have to do with each other: a relation to one another, members of the same party at the same time, or one guarantees for the other. atrion names the reason.

![The former contact in the History tab](../../../assets/screenshots/kontakt-pflegen/05-zusammengefuehrt.png)
