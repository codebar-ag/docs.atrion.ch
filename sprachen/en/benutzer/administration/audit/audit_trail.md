---
modul: audit_trail
version: 20.0.1.19.0
quelle: f191fce9
description: "The Audit app: an unchangeable log of all changes, sign-ins and access in atrion, with extracts and integrity checks."
---

# Audit

An unchangeable log: who viewed, did and changed what in atrion.

## Purpose

The audit answers questions from auditors, owners and data protection: who changed this value? Who signed in when? What data about a person is stored? Every change is recorded with its old and new value and the way it came in (interface, API, MCP or scheduled action), together with sign-ins, security and business events, the calls through the interfaces and read access to sensitive data (without field values). The audit is also the log of the other apps: the calls of the **API** and **MCP** apps and the **History** tab in every atrion record come from here. Entries are never changed and never deleted, not even after a period of time. They are chained to each other and anchored daily, with an independent timestamp once a timestamp service is set up. The audit never stores passwords or other secrets.

## Installation

The audit is part of every atrion installation, you do not install it separately. The pre-check installs it as the first module, so that every further installation is logged. The database needs PostgreSQL 19 or newer and its own database role for the audit; the pre-check checks both. If Odoo connects with full database rights, the installation sets up the role itself, otherwise your hosting partner does it.

In operation Odoo works with a second role that may only read the log and add to it. Your hosting partner names it in `odoo.conf`, in the section `[audit_trail]`, as `app_role`. The pre-check compares what this role may really do on the log with what is intended, and reports every difference.

## Features

| Feature | Where |
|---|---|
| [Audit overview](audit-dashboard.md) | **Audit › Overview** |
| [Tracing changes](aenderungen-nachvollziehen.md) | **Audit › Logs**, all entries in one list |
| [Audit extract for a person](audit-auszug-person.md) | **Audit › Reports › Audit extract person** |
| [Checking integrity](integritaet-pruefen.md) | **Audit › Integrity** |
| [Configuring the audit](audit-einstellungen.md) | **Audit › Configuration** |

Under **Reports** there are also the **Anchor list** and, for **Audit: Administrator**, **Export JSON Lines** for archiving.

What is in the log and what is not:

- **A change and its entry belong together.** Both are saved in one step. What was not saved leaves neither a change nor a business event, for example a dry run or a failed entry of a batch call. The call itself is still in the log, a dry run with the addition "(dry run)".
- **No entry, no change to access.** If the audit cannot write, atrion refuses changes to users, rights, keys, companies, API clients, OAuth clients, connected apps and AI providers: "Not saved: this change must be logged, and the audit log could not be written." For all other changes, the critical event **Log entries lost** is then in the log.
- **Events name records by their number** or their name, for example the number of the mandate, never by an internal database number.
- **Files** are in the log with name, size and checksum, not with their content. For an export and an extract, the event names the checksum (SHA-256) of the file. That way you prove which file went out.
- **Failed sign-ins** with an unknown login show a fingerprint instead of the login, because someone could have typed their password there.

## Settings

Under **Audit › Configuration › Settings** you decide what is logged: changes, sign-ins, the scope in the interface, calls through API and MCP, runs of scheduled actions and sensitive read access, and what is excluded from it. On top come the masking of sensitive data, the size of the log and the timestamp service for the daily anchors. Under **Audit › Configuration › Rules** you find the rules on what is excluded or masked; the rules with the source **In the code** come with atrion and cannot be changed. They say in words what they apply to, for example "Every field that shows its value as dots". Every change to these settings is itself a critical event in the log.

Your hosting partner sets three options on the server, in the section `[audit_trail]` of `odoo.conf`. Nobody can change them in atrion:

| Option | Meaning |
|---|---|
| `app_role` | The database role Odoo works with in operation |
| `tsa_trust` | File with the certificate of the timestamp service. Without it atrion fetches no timestamps, and existing ones count as a deviation |
| `anchor_export` | File outside the database to which atrion writes every daily anchor. The integrity check compares the log with it |

## Access rights

| Right | May |
|---|---|
| **Audit: Read** | View the overview, the whole log, reports, daily anchors and checks |
| **Audit: Administrator** | In addition rules, queue, integrity check, export and settings; the access data of the timestamp service only if the person is also **Settings administrator** |

The administration account has **Audit: Administrator** from the start and sees the **Audit** app on the home page. For everyone else you grant the rights individually; they are deliberately not part of **atrion Administrator**. Exception: **atrion Administrator** sees the calls through REST and MCP and the connections of the **API** and **MCP** apps. The **History** tab of a record is visible to everyone who sees the record, with the fields they may read. For some security and system events it only shows the kind to people without **Audit: Read**, and on users, API clients, OAuth clients, connected apps and AI providers only people with **Audit: Read** see it. Nobody can change or delete entries.
