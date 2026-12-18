---
modul: l10n_ch_locality
version: 20.0.1.14.0
quelle: 98b52c1
description: "Localities and municipalities: official Swiss postcodes, municipalities and districts in atrion, updated monthly, with correct addresses."
---

# Localities and municipalities

The official postcodes, localities, municipalities and districts of Switzerland and Liechtenstein, up to date every month.

## Purpose

The app loads two official directories and keeps them up to date:

| Directory | Source | What it contains |
|---|---|---|
| Postcodes | swisstopo, official directory of localities | Postcode with additional digits, locality, canton, municipality, language, coordinates and validity |
| Municipalities and districts | Federal Statistical Office (FSO) | Municipalities with FSO number, district and canton, and the successor municipality after a merger |

On every contact with an address in Switzerland or Liechtenstein, the locality, canton and municipality follow the postcode. When you type a postcode, atrion sets the locality and the canton; if a postcode has several localities, you pick the right one. An unknown postcode only gives a notice, and you can still save.

After every update atrion checks the addresses of all existing contacts: the locality, canton and municipality are added or corrected where they no longer match the directory. The log of the update shows how many contacts were corrected.

## Installation

Installed automatically with [atrion](../verwaltung/atrion.md); the pre-check counts the app among the required modules. The app itself does not depend on atrion and can be used in any other Odoo database too.

The app comes with the current state of the directories and loads it at installation: a new or reset database has the postcodes and municipalities right away, even without internet. The log shows this run with the trigger **Delivered**. After that, the update fetches the newest state once a month. For this the server must reach `data.geo.admin.ch` and `www.agvchapp.bfs.admin.ch`; your hosting partner sets this up. If that is not possible, upload the files yourself (see Settings).

## Features

| Feature | Where |
|---|---|
| View and search postcodes by postcode, locality, municipality or canton | **Master data › Registers › Postcodes** |
| View municipalities with district, canton, localities and mergers | **Master data › Registers › Municipalities** |
| View districts | **Master data › Registers › Districts** |
| Log of the updates, start an update by hand, upload a file | **Swiss registers › Localities and municipalities** |
| Locality, canton and municipality from the postcode | Address of a contact in **Management › Contacts › Contacts** |

Only Settings administrators see the app **Swiss registers** on the home screen. atrion only lists the registers under **Master data › Registers**; updating happens in **Swiss registers** only.

The directories are read only: only the update changes them. Entries that disappear are archived, never deleted, so old addresses keep their reference. Connected programs and AI assistants read postcodes and municipalities through the [atrion API](../../api/referenz/stammdaten/index.md) and the [MCP tools](../../mcp/werkzeuge/stammdaten.md).

## Settings

Under **Settings › Swiss registers**, block **Localities and municipalities**:

| Setting | Meaning |
|---|---|
| **Update automatically** | Update on or off (on by default), daily, weekly or monthly (monthly by default), with the date of the next update |
| **Update now** | Starts the update right away |
| **Updates** | The log of all runs with new, changed and archived entries, for the street directory of Swiss Post also with the streets and house numbers |

In the block **Street directory of Swiss Post** you switch on the update of the streets, house numbers and PO box postcodes of Swiss Post and enter the technical user and password you get from Swiss Post.

For servers without access to the sources, upload the files from swisstopo and the FSO yourself in the **Swiss registers** app.
An update stops without changing anything if the new file holds clearly fewer entries than the previous one; an incomplete file therefore never empties the directories.

## Access rights

| Role | May |
|---|---|
| **atrion User** | View postcodes, municipalities and districts |
| **Settings administrator** | In addition, in the app **Swiss registers**, view the log of the updates, start an update and upload files, and change the settings |
