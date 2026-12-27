---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: e6a26f5
description: "The Leases app of atrion: one lease per unit with its tenant, terms, linked leases and guarantees."
---

# Leases app

Leases from the draft on, with tenant, terms, guarantee and linked leases.

## Purpose

The app keeps every lease of a mandate with everything that belongs to it. No unit has two leases at the same time, and the history stays traceable.

## Installation

Install it under **Apps** as *atrion Leases*. It needs the [atrion](../atrion.md) app.

## Features

| Function | Where |
|---|---|
| [Record a lease](mietvertrag-erfassen.md) | **Management › Leases** |
| [Tenant and guarantee](mietpartei.md) | **Tenant** tab of the lease |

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
| Correct a change of tenant | no | yes |
| Archive leases, delete a mistake | no | yes |
