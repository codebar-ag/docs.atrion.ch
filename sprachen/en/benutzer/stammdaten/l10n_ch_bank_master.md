---
modul: l10n_ch_bank_master
version: 20.0.1.33.0
quelle: f191fce9
description: "Bank master: all Swiss banks from the SIX bank master in atrion, updated monthly; the bank follows from the IBAN."
---

# Bank master

All banks and financial institutions of Switzerland and Liechtenstein from the SIX bank master, up to date every month. The bank of a bank account follows from its IBAN.

## Purpose

Every Swiss and Liechtenstein IBAN holds the number of its bank in positions 5 to 9, the IID (formerly the bank clearing number). The SIX bank master gives the name, address, BIC and participation in payment traffic for every IID. When a bank merges, its successor is listed.

When you enter a bank account with a Swiss or Liechtenstein IBAN on a contact, atrion sets the bank, its name, the BIC, the address and the clearing number by itself. The country of the account is that of the bank, even if the contact lives abroad; if you enter another country, it stays. A notice on the bank account shows when something needs attention:

| Notice | Meaning |
|---|---|
| QR-IBAN | The IBAN is a QR-IBAN and only receives payments with a QR reference. The bank is the one that owns the QR-IID. |
| Bank merged | The bank has merged into another. The IBAN stays valid and the details of the successor apply; ask for the new IBAN when you get the chance. |
| Bank no longer valid | The bank is no longer in the bank master or is in liquidation. |
| Bank unknown | The IID is not in the bank master, for example because of a typo. |

After every update atrion also links existing bank accounts that have no bank yet. atrion only replaces the name, BIC and address if they are empty or still come from the bank; what you entered yourself stays.

## Installation

Installed automatically with [atrion](../verwaltung/atrion.md); the pre-check counts the app among the required modules. The app itself does not depend on atrion and can be used in any other Odoo database too.

Right after installation the app loads the bank master for the first time, then the newest state once a month. For this the server must reach `api.six-group.com`; your hosting partner sets this up. Until the first load, the pre-check shows a warning.

## Features

| Feature | Where |
|---|---|
| View and search banks by IID, name or BIC, with mergers, headquarters and bank accounts | **Master data › Registers › Bank master** |
| Log of the updates, start an update by hand | **Swiss registers › Sources › Bank master** |
| Bank from the IBAN, with notice | Bank account of a contact in **Management › Contacts › Contacts**, tab **Bank** |
| Find bank accounts with a merged, invalid or unknown bank and QR-IBANs | Filters in the Odoo list of bank accounts (**Contacts › Configuration › Bank Accounts**) |

Only Settings administrators see the app **Swiss registers** on the home screen. It has two menus: **Sources** with the updates of **Localities and municipalities**, of the **Consumer price index** and of the **Bank master**, and with the **Reference interest rate**, and **Settings**. atrion only lists the banks under **Master data › Registers**; updating happens in **Swiss registers** only.

The bank master is read only: only the update changes it. Banks that disappear or merge are archived, never deleted. Connected programs and AI assistants read the bank master through the [atrion API](../../api/referenz/stammdaten/index.md) and the [MCP tools](../../mcp/werkzeuge/stammdaten.md); the tool `bank_lookup_iban` gives the bank and the notice for an IBAN without saving anything.

The data comes from the bank master of SIX Interbank Clearing. The BIC is owned by SWIFT; SIX publishes it in the bank master with SWIFT's consent.

## Settings

Under **Settings › Swiss registers**, block **Bank master**:

| Setting | Meaning |
|---|---|
| **Update automatically** | Update on or off (on by default), daily, weekly or monthly (monthly by default), with the date of the next update |
| **Update now** | Starts the update right away |
| **Updates** | The log of all runs with new, changed, merged and archived banks |

Every change an update makes to the bank master is in the [audit](../administration/audit/audit_trail.md), with the run it comes from.
An update stops without changing anything if the new file holds clearly fewer banks than the previous one; an incomplete file therefore never empties the bank master.

## Access rights

| Role | May |
|---|---|
| **atrion User** | View the bank master; the bank is filled in on every bank account they enter |
| **Settings administrator** | In addition, in the app **Swiss registers**, view the log of the updates and start an update, and change the settings |
