---
modul: audit_trail
version: 20.0.1.0.0
quelle: 2181594
description: "The Audit app: an unchangeable log of all changes, sign-ins and access in atrion, with extracts and integrity checks."
---

# Audit

An unchangeable log: who viewed, did and changed what in atrion.

## Purpose

The audit answers questions from auditors, owners and data protection: who changed this value? Who signed in when? What data about a person is stored? Every change is recorded with its old and new value, together with sign-ins, security and business events and read access to sensitive data (without field values). Entries are never deleted, are chained to each other and are anchored daily with an independent timestamp. The audit never stores passwords or other secrets.

## Installation

Search for *Audit* under **Apps** and install it. The [pre-check](../../../installation/vorpruefung.md) installs it as the first module, so that every further installation is logged. The database needs PostgreSQL 14 or newer and its own database role for the audit; the pre-check checks both. If Odoo connects with full database rights, the installation sets up the role itself, otherwise your hosting partner does it.

## Features

| Feature | Where |
|---|---|
| [Audit dashboard](audit-dashboard.md) | **Audit › Dashboard** |
| [Tracing changes](aenderungen-nachvollziehen.md) | **Audit › Logs** |
| [Audit extract for a person](audit-auszug-person.md) | **Audit › Reports › Audit extract person** |
| [Checking integrity](integritaet-pruefen.md) | **Audit › Integrity** |
| [Configuring the audit](audit-einstellungen.md) | **Audit › Configuration** |

Under **Reports** there are also the **Anchor list** and, for **Audit: Administrator**, the **Export JSON Lines** for archiving.

## Settings

Under **Audit › Configuration › Settings** you decide what is logged: changes, sign-ins, the scope in the interface, calls through API and MCP, runs of scheduled actions and sensitive read access, and what is excluded from it. Every change to these settings is itself a critical event in the log.

## Access rights

| Right | May |
|---|---|
| **Audit: Read** | View the dashboard, the whole log, reports, daily anchors and checks |
| **Audit: Administrator** | In addition settings and rules, queue, partitions, integrity check and export |

The administration account has **Audit: Read** from the start and sees the **Audit** app on the home page. For everyone else you grant the rights individually; they are deliberately not part of **atrion Administrator**. Nobody can change or delete entries.
