---
modul: l10n_ch_rent_index
version: 20.0.1.33.0
quelle: f191fce9
description: "Reference interest rate and consumer price index in atrion: the official figures for Swiss rents, with a reminder and updates."
---

# Reference interest rate and consumer price index app

The two official figures Swiss rents are based on: the mortgage reference interest rate and the consumer price index.

## Purpose

The Federal Office for Housing (BWO) announces the **reference interest rate** on the first working day of March, June, September and December; it applies from the day after. The Federal Statistical Office (BFS) publishes the **consumer price index** every month. For any day atrion knows the rate in force and the last published index.

## Installation

Installed automatically with [atrion](../verwaltung/atrion.md). The reference interest rates since March 2010 and the index since December 2025 are included. For further values the server must reach `dam-api.bfs.admin.ch`; your hosting partner sets that up. Without this access the existing values stay usable.

## Features

**Master data › Registers › Reference interest rate** shows every rate with the day it applies from.

![List of reference interest rates](../../assets/screenshots/l10n_ch_rent_index/01-referenzzinssatz.png)

After every announcement an activity reminds the responsible Settings administrator. If the rate stays the same, they open the latest entry and click **Confirm unchanged**; only they see this button. If the rate changes, **atrion Administrator** or the Settings administrator enters it with **New**: the rate and **Valid from**, tomorrow at the latest, because a rate applies from the day after its publication. That also settles the reminder.

**Master data › Registers › Consumer price index** shows the index per month and index base. Compare only values on the same index base; atrion does not convert them.

![List of the consumer price index](../../assets/screenshots/l10n_ch_rent_index/02-landesindex.png)

If a month is missing, for example because the server cannot reach the BFS, **atrion Administrator** or a Settings administrator enters it with **New**. That only works for a month that has begun. They correct a wrong value in the entry. An update does not overwrite it, and the correction is in the [audit](../administration/audit/audit_trail.md). Entries are archived, never deleted.

Connected programs and AI assistants read both series through the [atrion API](../../api/index.md) and [MCP](../../mcp/index.md); `rent_index_lookup` gives the rate in force and the last index for a day.

## Settings

Under **Settings › Swiss registers**, block **Rent indexes**, you choose who is reminded of the reference interest rate and how often the index updates (weekly by default). **Sources › Consumer price index updates** shows every run; **Update now** starts a new one.

## Access rights

| Role | May |
|---|---|
| **atrion User** | view both lists |
| **atrion Administrator** | also enter, correct and archive values by hand |
| **Settings administrator** | view both lists in the **Swiss registers** app, enter, correct and archive values, confirm the reference interest rate with **Confirm unchanged**, start the update and change the settings |
