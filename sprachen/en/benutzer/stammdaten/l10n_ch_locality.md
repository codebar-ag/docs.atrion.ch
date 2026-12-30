---
modul: l10n_ch_locality
version: 20.0.1.33.0
quelle: f191fce9
description: "Localities and municipalities: official Swiss postcodes, municipalities, districts, cantons and streets in atrion, kept current."
---

# Localities and municipalities

The official postcodes, localities, municipalities and districts of Switzerland and Liechtenstein, up to date every month, plus the 26 cantons and on request the street directory of Swiss Post.

## Purpose

The app loads the official directories and keeps them up to date:

| Directory | Source | What it contains |
|---|---|---|
| Postcodes | swisstopo, official directory of localities | Postcode with additional digits, locality, canton, municipality, language, coordinates and validity |
| Municipalities and districts | Federal Statistical Office (FSO) | Municipalities with FSO number, district and canton, and the successor municipality after a merger |
| Streets and house numbers | Swiss Post, street directory (free for business customers, with access) | Streets with postcode, locality and canton, their house numbers and PO box and company postcodes |

On every contact with an address in Switzerland or Liechtenstein, the locality, canton and municipality follow the postcode. When you type a postcode, atrion sets the locality and the canton; if a postcode has several localities, you pick the right one. An unknown postcode only gives a notice, and you can still save.

After every update atrion checks the addresses of all existing contacts: the locality, canton and municipality are added or corrected where they no longer match the directory. The log of the update shows how many contacts were corrected.

## Installation

Installed automatically with [atrion](../verwaltung/atrion.md); the pre-check counts the app among the required modules. The app itself does not depend on atrion and can be used in any other Odoo database too.

Right after installation the app loads the postcodes and municipalities for the first time, then the newest state once a month. For this the server must reach `data.geo.admin.ch` and `www.agvchapp.bfs.admin.ch`; your hosting partner sets this up. Until the first load, the pre-check shows a warning. The app loads the street directory of Swiss Post as soon as the Swiss Post access is entered in the settings, then every two weeks.

## Features

| Feature | Where |
|---|---|
| View and search postcodes by postcode, locality, municipality or canton | **Master data › Registers › Postcodes** |
| View municipalities with district, canton, localities and mergers | **Master data › Registers › Municipalities** |
| View districts | **Master data › Registers › Districts** |
| View the 26 cantons with BFS number and abbreviation; a canton opens with its municipalities and districts | **Master data › Registers › Cantons** |
| View and search the streets of Swiss Post by name, postcode, locality or canton; a street opens with its house numbers | **Master data › Registers › Streets** |
| Log of the updates, start an update by hand | **Swiss registers › Sources › Localities and municipalities** |
| Locality, canton and municipality from the postcode | Address of a contact in **Management › Contacts › Contacts** |

Only Settings administrators see the app **Swiss registers** on the home screen. It has two menus: **Sources** with the updates of **Localities and municipalities**, of the **Consumer price index** and of the **Bank master**, and with the **Reference interest rate**, and **Settings**. atrion only lists the registers under **Master data › Registers**; updating happens in **Swiss registers** only.

Each canton exists exactly once. Its name appears in the language of the person working, and the search finds it in any language, for example with «Genève» or «Genf».

The directories are read only: only the update changes them. Entries that disappear are archived, never deleted, so old addresses keep their reference. That is why a municipality also shows its archived localities and, under **Predecessors**, the municipalities that merged into it. Only streets and house numbers of Swiss Post are deleted, and only once two files in a row no longer have them. Connected programs and AI assistants read postcodes and municipalities through the [atrion API](../../api/referenz/stammdaten/index.md) and the [MCP tools](../../mcp/werkzeuge/stammdaten.md).

## Settings

Under **Settings › Swiss registers**, block **Localities and municipalities**:

| Setting | Meaning |
|---|---|
| **Update automatically** | Update on or off (on by default), daily, weekly or monthly (monthly by default), with the date of the next update |
| **Update now** | Starts the update right away |
| **Updates** | The log of all runs, for each run with the counts **New**, **Changed**, **No longer valid** and **Unchanged**; for the street directory of Swiss Post, streets and house numbers count too |
| **Show the canton emblems** | Shows the coat of arms next to the canton in the registers (off by default). The law restricts the use of coats of arms; clarify it before you switch them on |

In the block **Street directory of Swiss Post** you switch on the update of the streets, house numbers and PO box postcodes of Swiss Post and enter the technical user and password you get from Swiss Post. Without the street directory atrion checks no streets and house numbers: the [data check](../datenqualitaet/index.md) **Postal addresses** and the address check through the API then report an error instead of reporting every address as unknown.

Every change an update makes to the directories is in the [audit](../administration/audit/audit_trail.md), with the run it comes from.
An update stops without changing anything if the new file holds clearly fewer entries than the previous one; an incomplete file therefore never empties the directories.

## Access rights

| Role | May |
|---|---|
| **atrion User** | View postcodes, municipalities, districts, cantons and streets |
| **Settings administrator** | In addition, in the app **Swiss registers**, view the log of the updates and start an update, and change the settings |
