---
description: "Which tables Odoo's /json/2 refuses in atrion and why, and why there is no import from CSV or Excel. Exports stay."
---

# Odoo's interface and CSV import

Data of atrion changes in three ways only: in the web interface, through the [REST API](grundlagen.md) and through [MCP](../mcp/index.md). Odoo's own ways beside them are closed for this data.

## What /json/2 refuses

`/json/2` is Odoo's interface that reads and writes every table directly. It stays open for Odoo's tables. For the data of atrion it refuses every call, reading included:

| Data | Table | `/json/2` | Use instead |
|---|---|---|---|
| Everything atrion itself brings: mandates, parties, properties, buildings, units, leases, inbox, AI, settings, teams and their members | all `atrion.*` | refused | REST API, MCP, web interface |
| Contacts with their addresses | `res.partner` | refused | REST API, MCP, web interface |
| Bank accounts of the contacts | `res.partner.bank` | refused | REST API, MCP, web interface |
| Companies: every mandate has its own | `res.company` | refused | REST API, MCP, web interface |
| Documents of the mandates | `documents.document` | refused | REST API, MCP, web interface |
| Other tables of Odoo, for example journal entries, accounts and taxes | for example `account.move` | open, with the rights of the user | |

The answer has the status `403` and names the way through `/api/atrion/v1`. The same applies to the older ways of Odoo, `/jsonrpc` and `/xmlrpc`.

## Why

- **Rules:** with every change atrion checks rights, periods, reasons and notes. Writing to a table directly bypasses the texts and processes behind them.
- **Audit:** an operation of atrion is in the audit with its name, client and result. Direct access only shows that a field has changed.
- **Stability:** tables and fields change with atrion. The operations have a version your program can rely on.
- **Limits of the client:** atrion defines which mandates and operations an API client sees. `/json/2` does not know these limits.

Contacts, bank accounts, companies and documents are stored in tables of Odoo, but they belong to atrion. That is why the same applies to them.

## No import from CSV or Excel

Lists in atrion have no import from a CSV or Excel file. A file knows neither a dry run across several lists nor reasons, notes or references between records; the result is data nobody can explain later.

- **To take over many records:** use the batch call of the REST API, as a dry run first, see [Writing](grundlagen.md#writing).
- **To enter single records:** use the web interface.
- **Exports stay:** you can still download every list as an Excel or CSV file, see [Exporting](../benutzer/im-alltag/daten-austauschen/exportieren.md).
