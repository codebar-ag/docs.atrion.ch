---
modul: audit_trail
version: 20.0.1.9.1
quelle: 7b7a11a
description: "The Audit app: an unchangeable log of all changes, sign-ins and access in atrion, with extracts and integrity checks."
---

# Audit

An unchangeable log: who viewed, did and changed what in atrion.

## Purpose

The audit answers questions from auditors, owners and data protection: who changed this value? Who signed in when? What data about a person is stored? Every change is recorded with its old and new value and the way it came in (interface, API, MCP or scheduled action), together with sign-ins, security and business events, the calls through the interfaces and read access to sensitive data (without field values). The audit is also the log of the other apps: the calls of the **API** and **MCP** apps and the **History** tab in every atrion record come from here. Entries are never deleted, are chained to each other and are anchored daily with an independent timestamp. The audit never stores passwords or other secrets.

## Installation

Search for *Audit* under **Apps** and install it. The pre-check installs it as the first module, so that every further installation is logged. The database needs PostgreSQL 14 or newer and its own database role for the audit; the pre-check checks both. If Odoo connects with full database rights, the installation sets up the role itself, otherwise your hosting partner does it.

## Features

| Feature | Where |
|---|---|
| [Audit overview](audit-dashboard.md) | **Administration › Monitoring › Audit › Overview** |
| [Tracing changes](aenderungen-nachvollziehen.md) | **Administration › Monitoring › Audit › Logs**, all entries in one list |
| [Audit extract for a person](audit-auszug-person.md) | **Administration › Monitoring › Audit › Reports › Audit extract person** |
| [Checking integrity](integritaet-pruefen.md) | **Administration › Monitoring › Audit › Integrity** |
| [Configuring the audit](audit-einstellungen.md) | **Administration › Monitoring › Audit › Configuration** |

Under **Reports** there are also the **Anchor list** and, for **Audit: Administrator**, **Export JSON Lines** for archiving.

## Settings

Under **Administration › Monitoring › Audit › Configuration › Settings** you decide what is logged: changes, sign-ins, the scope in the interface, calls through API and MCP, runs of scheduled actions and sensitive read access, and what is excluded from it. On top come the masking of sensitive data, the retention and the timestamp service for the daily anchors. Under **Administration › Monitoring › Audit › Configuration › Rules** you find the rules on what is excluded or masked; the rules with the source **In the code** come with atrion and cannot be changed. Every change to these settings is itself a critical event in the log.

## Access rights

| Right | May |
|---|---|
| **Audit: Read** | View the overview, the whole log, reports, daily anchors and checks |
| **Audit: Administrator** | In addition settings and rules, queue, integrity check and export |

The administration account has **Audit: Administrator** from the start and sees the audit under **Administration › Monitoring**; without atrion it is an app of its own on the home page. For everyone else you grant the rights individually; they are deliberately not part of **atrion Administrator**. Exception: **atrion Administrator** sees the calls through REST and MCP and the connections of **API** and **MCP**. The **History** tab of a record is visible to everyone who sees the record, with the fields they may read. Nobody can change or delete entries.
