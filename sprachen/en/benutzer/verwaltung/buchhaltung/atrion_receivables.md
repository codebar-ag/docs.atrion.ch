---
modul: atrion_receivables
version: 20.0.1.0.0
quelle: 9f334892
description: "The Receivables app of atrion: take over, reverse and look up the opening balances of tenants and owners per mandate."
---

# Receivables app

What tenants and owners owe, or have paid too much, when they start in atrion.

## Purpose

A mandate that moves to atrion brings open amounts from the books kept before. The app takes them over in one entry per mandate: one line per account, with the contact, the property and, when it is exactly one, the lease or the unit ownership.

atrion does not charge rents yet. The balances therefore stay as you took them over until somebody books on them.

## Installation

The app is part of every atrion installation, you do not install it separately: the command `odoo atrion_setup` sets it up, also on an instance that exists already. It builds on the [Leases](../mietvertraege/atrion_contracts.md) app and the accounting of Odoo Enterprise.

## Features

| Function | Where |
|---|---|
| [Opening balances](eroeffnungssaldi.md) | **Accounting › Transactions › Opening balances** |
| [Financial year of the mandate](../mandate/mandat-anlegen.md#notes) | **Financial year ends in** field of the mandate |

Connected programs and AI assistants work with the same balances, rules and rights through the [atrion API](../../../api/index.md) and [MCP](../../../mcp/index.md).

## Settings

None.

## Access rights

People with the **Bookkeeper** right in accounting enter and reverse opening balances, for the mandates they see.
