---
description: "The Data Checks app: atrion checks contacts, bank accounts, addresses, buildings and leases in the background and lists what someone should look at."
---

# Data Checks

atrion checks your data in the background, for example addresses against the street directory of Swiss Post or buildings against the GWR. Whatever stands out appears as a **finding** in the **Data Checks** app. You look at it, apply a proposal or dismiss it.

<div class="atrion-karten" markdown>
[**Working on findings** Look at findings, apply a proposal or dismiss a finding.](befunde-bearbeiten.md)
[**Setting up the checks** Switch checks on and off, set their interval and check one or more right away.](pruefungen-einstellen.md)
</div>

## The checks

| Category | Check | What it finds | Source |
|---|---|---|---|
| Bank accounts | **Bank of the IBAN** | The bank has merged, is no longer valid or the IID is unknown. | SIX |
| Bank accounts | **IBAN and QR-IBAN** | QR-IBAN entered as an ordinary account, wrong check digit. | |
| Bank accounts | **Bank accounts of the mandates** | Account of the mandate not confirmed yet or held in another name, mandate without a bank account of its own, bank journal without a bank account. | |
| Municipalities and localities | **Postal addresses** | Unknown postcode, street or house number, different spelling. | Swiss Post |
| Municipalities and localities | **Dissolved municipalities** | The municipality no longer exists, with the municipality it went into. | FSO |
| Municipalities and localities | **Postcode, city and canton** | City or canton do not match the postcode, the postcode is no longer valid. | swisstopo |
| Commercial register | **Commercial register** | Company deleted or in liquidation, name, address, legal form, commercial register number or seat different. | ZEFIX |
| Commercial register | **UID proposal** | Companies without UID for which ZEFIX knows exactly one entry with that name. | ZEFIX |
| Commercial register | **Same UID** | Companies with the same UID. | |
| Commercial register | **VAT number** | Mandate liable for VAT but not registered or deleted, or the other way round. | UID register (FSO) |
| Buildings and units | **Missing GWR ids** | Buildings without EGID and units without EWID, with a proposal from the GWR. | GWR |
| Buildings and units | **Buildings** | EGID unknown or demolished, address, year built or floors different. | GWR |
| Buildings and units | **Units** | Rooms or area different from the dwelling in the GWR. | GWR |
| Buildings and units | **EGRID** | EGRID of the property missing or different from the official cadastral survey. | GWR |
| Buildings and units | **Value quotas** | Condominium properties whose value quotas of the units do not add up to 1000 ‰. | |
| Leases | **Definitive rent** | Active leases without a rent, or with a provisional one only. | |
| Leases | **Basis of the rent** | Reference interest rate, index or cost level missing. | |
| Leases | **Maximum of the deposit** | Active leases of living space whose deposits are above three gross rents, with the amount and the maximum. A lease with a recorded reason does not appear. | |
| Leases | **Day of the deposit** | Active leases with a deposit that was provided on a day nobody knows, with the amount. | |
| Leases | **Fixed term over** | The fixed term is over, without a termination and without a later lease of the unit. A draft counts as a later lease. | |
| Contacts | **Phone and email** | Invalid numbers and addresses, at the top of the contact as under **Further communication**, or not in the format atrion uses. | |
| Contacts | **Persons** | Deceased persons who are still members or owners, expired residence permits. | |
| Contacts | **Possible duplicates** | Contacts with the same name and the same address. | |

The two checks with ZEFIX are switched off at the start because they need access to ZEFIX. All others run from the start.

## Confirming the bank accounts of the mandates

An invoice of a mandate can be posted only once its bank account is confirmed. atrion confirms none by itself: a person compares the IBAN with a document of the bank, for example an account statement, and confirms the account.

You confirm an account wherever you are working:

| Where | Button |
|---|---|
| Mandate, tab **Bank** | **Confirm** in the row of the account |
| Contact of the company of the mandate, tab **Bank** | **Confirm** in the row of the account |
| **Data Checks › Findings**, filter **Account not confirmed** | **Confirm accounts**, in the finding or at the top of the list for several together |

1. Open the mandate and its tab **Bank**. It shows the accounts that apply today with **Holder**, **IBAN**, **Bank** and **Confirmed**. **Edit accounts** leads to the contact where accounts are entered and corrected.

    ![Tab Bank of a mandate with an account that is not confirmed yet](../../assets/screenshots/mandatskonten/01-mandat.png)

2. Compare the IBAN with the document of the bank and click **Confirm**. Accounts of tenants and suppliers do not have the button.
3. The dialog counts the accounts you confirm and lists them. Accounts it leaves out are named one by one with the reason under **These accounts cannot be confirmed**. Click **Confirm accounts**.

    ![Confirming a bank account](../../assets/screenshots/mandatskonten/02-bestaetigen.png)

From then on the accounts may stand on the invoices of the mandates, and payments may go to them. The audit records who confirmed, and the finding is done.

| What you see | What you do |
|---|---|
| A message about who can confirm appears in place of the dialog | **atrion Administrator** and people with the right **Validate bank account** may confirm. The message names them. A system administrator gives the single right on the user, under **Settings › Users**. |
| "The account has another IBAN than the one you compared: …" | Somebody changed the IBAN while the dialog was open. Compare it with the document of the bank again, then confirm. |
| "… is held in the name of …, not of …" | Correct the holder on the contact, or end the account there in the column **Valid until**. It is [hidden](../im-alltag/finden-und-ordnen/spalten-anpassen.md) at first. |
| "… is no longer in use" | The account has ended. Confirm the account that applies today. |
| Finding **Mandate without a bank account of its own** | Enter the account on the contact of the mandate, tab **Bank**. |
| Finding **Bank journal of the mandate without a bank account** | Choose the account in the bank journal. **Go to journal** in the finding leads there if you may administer accounting. |

![The message names the people with the right](../../assets/screenshots/mandatskonten/03-wer-kann-bestaetigen.png)

atrion does not check mandates in draft yet; confirm their accounts on the mandate or on the contact. Through the interface: `mandate_bank_account_search`, `mandate_bank_account_read` and `mandate_bank_account_confirm`. When confirming, you send the `iban` you compared with the document of the bank.
