---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: 65ef1558
description: "The Leases app of atrion: one lease per unit with its tenant, terms, linked leases and guarantees."
---

# Leases app

Leases from the draft on, with tenant, terms, guarantee and linked leases.

## Purpose

The app keeps every lease of a mandate with everything that belongs to it. No unit has two leases at the same time, and the history stays traceable.

## Installation

The app comes with [atrion](../atrion.md), you do not install it separately.

## Features

| Function | Where |
|---|---|
| [Record a lease](mietvertrag-erfassen.md) | **Management › Leases › Enter lease** |
| [Tenant and guarantee](mietpartei.md) | **Tenant** tab of the lease |
| [Rent](mietzins.md) | **Rent** tab of the lease, **Management › Leases › Rents of the leases** |
| [Rent basis](mietzinsbasis.md) | With the rent, **Management › Leases › Rent bases** |
| [Deposit](kaution.md) | **Deposit** tab of the lease, **Management › Leases › Deposits** |
| [VAT option](mwst-option.md) | **Terms** tab of the lease, **Finances** tab of the property |
| [Terminate a lease](mietvertrag-kuendigen.md) | **Terminate** button in the lease |
| [Hand over leases to the next management](../bestand/index.md#ending-a-property) | When ending the property or the mandate, filter **Management handed over** |
| [Rent roll](mieterspiegel.md) | **Management › Leases › Rent roll**, button on mandate and property |
| [Print a lease](mietvertrag-drucken.md) | **Print lease** button in the lease |

The **Leases** button on a mandate, property, unit and contact opens the matching leases.

Connected programs and AI assistants work with the same leases and rights through the [atrion API](../../../api/index.md) and [MCP](../../../mcp/index.md).

## Settings

The app has no settings of its own. The lease types are under **Master data › Portfolio › Lease types**. The list is locked because atrion derives the notice periods from it.

## Access rights

Whoever sees a mandate sees its leases.

| Task | atrion User | atrion Administrator |
|---|---|---|
| View, record and activate leases | yes | yes |
| Change the tenant, keep guarantees | yes | yes |
| Discard a draft you entered yourself | yes | yes |
| Correct a rent, a change of tenant or a guarantee, with a note | yes | yes |
| Hand over leases to the next management | no | yes |
| Archive leases, delete a mistake | no | yes |
