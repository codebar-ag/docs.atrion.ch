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
| Municipalities and localities | **Postal addresses** | Unknown postcode, street or house number, different spelling. | Swiss Post |
| Municipalities and localities | **Dissolved municipalities** | The municipality no longer exists, with the municipality it went into. | FSO |
| Municipalities and localities | **Postcode, place and canton** | Place or canton do not match the postcode, the postcode is no longer valid. | swisstopo |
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
| Leases | **Fixed term over** | The fixed term is over, without a termination and without a later lease of the unit. A draft counts as a later lease. | |
| Contacts | **Phone and email** | Invalid numbers and addresses, at the top of the contact as under **Further communication**, or not in the format atrion uses. | |
| Contacts | **Persons** | Deceased persons who are still members or owners, expired residence permits. | |
| Contacts | **Possible duplicates** | Contacts with the same name and the same address. | |

The two checks with ZEFIX are switched off at the start because they need access to ZEFIX. All others run from the start.
