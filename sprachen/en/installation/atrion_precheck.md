---
modul: atrion_precheck
version: 20.0.1.2.0
quelle: c1411919
description: "atrion Pre-check app: checks whether an Odoo database has everything atrion needs and shows what is still missing."
---

# atrion Pre-check

Checks whether an Odoo database has everything atrion needs and shows what is still missing. The pre-check is the first step when you [set up atrion](index.md).

## Purpose

Before you install atrion, you see at a glance whether the database is ready. Every item is green, yellow or red, and each one says what needs to be done.

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Among other things, it checks:

| Area | What is checked |
|---|---|
| Odoo | Version and edition: Odoo Enterprise with accounting (module `accountant`) is required |
| Modules | All Odoo modules atrion and its areas (foundation, settings, master data, contacts and parties, mandates, portfolio, leases, data checks) need, including [Localities and municipalities](../benutzer/stammdaten/l10n_ch_locality.md) the [bank master](../benutzer/stammdaten/l10n_ch_bank_master.md) and the registers for ZEFIX and the GWR |
| Database | Version (PostgreSQL 19 or newer), the pgvector extension for the AI features and the rights for the change log: in operation Odoo works with a database role of its own that may only read the log and add to it; only the role for updates may manage it. If the role in operation can change the log, or there is only one role for everything, that is a warning. Once the [audit](../benutzer/administration/audit/audit_trail.md) is installed, the pre-check also compares every right of this role on the log with the intended one; a difference is a warning too |
| PDF documents | Whether letters and QR bills can be created, and whether atrion can read the text of documents and scans |
| Localisation | German, French, Italian and English; company in Switzerland with Swiss francs; whether postcodes, municipalities and the bank master are loaded and at most 45 days old (otherwise a warning) |
| Security | Two-factor sign-in required, sign-up by invitation only, database manager off (`list_db`), default administrator archived, no mail alias open to everyone. Only warnings here; they never stop the installation |

## Installation

Search for *atrion Pre-check* under **Apps** and install it. The app runs on every Odoo database of version 20 and also tells you there when Enterprise or accounting is missing. Afterwards the **Pre-check** app with the dark atrion icon is on the home page.

## Features

| Feature | Where |
|---|---|
| [Viewing the report](vorpruefung.md) | **Pre-check** app on the home page |
| Checking again after a change | **Run again** button in the report |
| Installing missing modules | **Install missing modules** button in the report; the audit always comes first |

## Settings

None.

## Access rights

Only the administration sees the **Pre-check** app. It is hidden for everyone else.
